"""Location of the Customer Support Agent checkout this fork reuses.

The chat runtime is forked from Customer Support Agent `poc/multi_turn`. Its FAQ
retrieval, manual registry, catalog assets and `.env` stay in that checkout.
Set CSA_ROOT to override the default sibling layout.
"""

import os
from pathlib import Path

_DEFAULT = Path(__file__).resolve().parents[4] / "01_customer-support-agent/customer-support-agent"
ROOT = Path(os.environ.get("CSA_ROOT", _DEFAULT)).resolve()
if not (ROOT / "poc/single_turn/agent.py").exists():
    raise SystemExit(f"Customer Support Agent checkout not found; set CSA_ROOT (tried {ROOT})")
