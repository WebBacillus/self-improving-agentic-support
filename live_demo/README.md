# Live Demo: Chat to Writer Agent

Two local apps for the presentation. They show the write path live and never change the frozen memory.

- **Chat (port 8601):** a fork of Customer Support Agent `poc/multi_turn` at revision `8b39f8c`. It chats normally. When the customer presses "ขอความช่วยเหลือจากเจ้าหน้าที่" or asks for a human in text, the recorded support summary and transcript are posted to the back office.
- **Back office (port 8602):** receives each case in real time and retrieves from the frozen v4 KB and memory. It then assumes a staff agent took over and fixed the case: the staff view lists the retrieved FAQs plus a search over all 271, with an AI suggestion pre-selected, and "Resolve case with this FAQ" records the verified reference. The experiment's trigger rule follows: if the confirmed FAQ was outside the top-2 the model saw (an evidence miss), the case goes straight to the experiment's Writer Agent with no anchor-by-anchor approval, then the experiment's candidate validation, then a rank preview. A hit writes nothing, with a "Run Writer anyway (demo only)" button. Proposed anchors appear as drafts in the memory panel and are not saved.

The rank preview uses the source case itself, so it is a demonstration, not a measured result.

## Run

```sh
live_demo/start.sh --match-language
```

Then open `http://127.0.0.1:8601` (chat) and `http://127.0.0.1:8602` (back office).

Requirements: the private v4 benchmark and run artifacts in their original paths, the Customer Support Agent checkout (set `CSA_ROOT` if it is not at the default sibling path), its `poc/truex_manuals/.venv`, the running FAQ Qdrant service, and `OPENAI_API_KEY` in the environment or the Customer Support Agent `.env`.

`--match-language` appends one sentence to the frozen Writer prompt so Thai chats get Thai anchors, and the page labels the prompt accordingly. Without it, the Writer prompt is exactly the experiment's and writes English anchors, which match Thai queries below the 0.49 threshold.

Local state (chat SQLite and cached KB embeddings) is written to `live_demo/.local/`.
