"""OpenAI requests with exact token checks, bounded validation repair and traces."""

import copy
import json
import os
import time

from pydantic import ValidationError


class ContextCapacityError(ValueError):
    pass


def strict_schema(schema):
    """Require model outputs even for fields with local legacy-fixture defaults."""
    if isinstance(schema, dict):
        schema.pop("default", None)
        if "properties" in schema:
            schema["required"] = list(schema["properties"])
        for value in schema.values():
            strict_schema(value)
    elif isinstance(schema, list):
        for value in schema:
            strict_schema(value)
    return schema


class OpenAIModel:
    def __init__(
        self,
        client,
        record,
        *,
        model="gpt-6-luna",
        context_limit=None,
        output_reserve=4000,
        prices=None,
    ):
        self.client, self.record, self.model = client, record, model
        self.context_limit, self.output_reserve = context_limit, output_reserve
        self.prices = prices
        # None means no runtime cap: the full history is sent and only the
        # provider's own window applies. Tokens are still counted for measurement.
        if context_limit is not None and context_limit <= output_reserve + 512:
            raise ValueError("Context limit must reserve output and overhead")

    def metadata(self, role, started, usage, status):
        usage = usage.model_dump() if hasattr(usage, "model_dump") else usage
        data = usage or {}
        cached = (data.get("input_tokens_details") or {}).get("cached_tokens")
        tokens_in, tokens_out = data.get("input_tokens"), data.get("output_tokens")
        price = self.prices or {}
        estimate = None
        if (
            isinstance(tokens_in, int)
            and isinstance(tokens_out, int)
            and isinstance(cached, int)
        ) and all(
            k in price
            for k in ["input_per_million", "cached_per_million", "output_per_million"]
        ):
            estimate = (
                (tokens_in - cached) * price["input_per_million"]
                + cached * price["cached_per_million"]
                + tokens_out * price["output_per_million"]
            ) / 1_000_000
        return {
            "role": role,
            "model": self.model,
            "status": status,
            "latency_seconds": time.monotonic() - started,
            "usage": usage,
            "input_tokens": tokens_in,
            "output_tokens": tokens_out,
            "cached_input_tokens": cached,
            "estimated_cost": estimate,
            "currency": price.get("currency"),
            "pricing_version": price.get("version"),
        }

    def generate(self, role, instructions, payload, schema, validate):
        working = copy.deepcopy(payload)
        # State history and request history refer to one representation, not two copies.
        working["state"] = {
            k: v for k, v in working.get("state", {}).items() if k != "history"
        }
        history = working.get("history", [])
        trimmed = 0
        for attempt in range(2):
            params = {
                "model": self.model,
                "instructions": instructions,
                "input": json.dumps(working, ensure_ascii=False, sort_keys=True),
                "text": {
                    "format": {
                        "type": "json_schema",
                        "name": schema.__name__,
                        "schema": strict_schema(schema.model_json_schema()),
                        "strict": True,
                    }
                },
                "reasoning": {"effort": "none"},
                "truncation": "disabled",
            }
            # Count the same structured schema/instructions/input that will be sent.
            while True:
                counted = self.client.responses.input_tokens.count(
                    **params
                ).input_tokens
                if (
                    self.context_limit is None
                    or counted + self.output_reserve + 512 <= self.context_limit
                ):
                    break
                if not history:
                    self.record(
                        {
                            "role": role,
                            "status": "context_capacity_error",
                            "request": params,
                            "input_tokens_counted": counted,
                            "history_messages_trimmed": trimmed,
                            "usage": None,
                            "estimated_cost": None,
                        }
                    )
                    raise ContextCapacityError(
                        "Context capacity exceeded after trimming history; unchanged Retry will fail again"
                    )
                # Drop the standalone opening first, then oldest complete rounds.
                # Full persisted history is untouched, including legacy chats without an opening.
                removed = (
                    1 if history[0]["role"] == "assistant" else min(2, len(history))
                )
                del history[:removed]
                trimmed += removed
                working["history"] = history
                params["input"] = json.dumps(
                    working, ensure_ascii=False, sort_keys=True
                )
            started, response, usage = time.monotonic(), None, None
            call = {
                "request": dict(
                    params, max_output_tokens=self.output_reserve, store=False
                ),
                "input_tokens_counted": counted,
                "history_messages_trimmed": trimmed,
                "regeneration": attempt,
            }
            try:
                response = self.client.responses.create(**call["request"])
                usage = response.usage
                if response.status != "completed" or not response.output_text:
                    raise ValueError(
                        "Model refused or did not complete structured output"
                    )
                parsed = schema.model_validate_json(response.output_text)
                validate(parsed)
            except (ValidationError, ValueError) as error:
                call.update(self.metadata(role, started, usage, "invalid_output"))
                call.update(
                    output_text=getattr(response, "output_text", None),
                    validation_error=str(error),
                )
                self.record(call)
                if attempt == 1:
                    raise ValueError(
                        "Generated output could not be validated after one regeneration"
                    ) from error
                working["validation_feedback"] = str(error)
                continue
            except Exception as error:  # noqa: BLE001 - normalize provider failures without exposing credentials
                call.update(self.metadata(role, started, usage, "provider_error"))
                call["error_type"] = type(error).__name__
                self.record(call)
                # Transport errors are retried only by an explicit user Retry.
                raise RuntimeError(
                    "Model service unavailable; check local API configuration and retry"
                ) from None
            call.update(self.metadata(role, started, usage, "completed"))
            call["output"] = parsed.model_dump()
            self.record(call)
            return parsed
        raise AssertionError("Unreachable")


def pricing_from_environment():
    """Optional explicit versioned prices; never guess a current model price."""
    raw = os.environ.get("MULTITURN_PRICING_JSON")
    if not raw:
        return None
    price = json.loads(raw)
    for key in ("input_per_million", "cached_per_million", "output_per_million"):
        if type(price.get(key)) not in (float, int) or price[key] < 0:
            raise ValueError("Invalid model price configuration")
    if not price.get("currency") or not price.get("version"):
        raise ValueError("Pricing currency and version are required")
    return price
