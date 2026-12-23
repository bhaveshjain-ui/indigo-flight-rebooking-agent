# IndiGo flight rebooking voice agent

An outbound voice agent on Bolna. It calls a passenger whose flight is cancelled, verifies them, offers new flights, then rebooks or refunds after a clear yes.

Case study for Mesa School with a mock API and mock data. Not affiliated with or endorsed by IndiGo.

## Architecture

```mermaid
flowchart LR
  P[Passenger] <--> C[Phone or web call]
  C --> S[STT] --> L[LLM + system prompt] --> T[TTS] --> C
  L --> G[get_booking] --> A[(Mesa Sandbox API)]
  L --> F[get_alternative_flights] --> A
  L -->|clear yes| R[rebook_flight] --> A
  L -->|all declined + clear yes| X[refund_booking] --> A
  L -->|asks for a human, or cannot be solved| S[Support team will reach out, goodbye]
  L -->|emergency| H[Say call 112, then Transfer Call]
```

## What is here

| Path | Contents |
|---|---|
| `prompt/` | Welcome message, system prompt, hangup prompt |
| `tools/` | Tool JSON with a placeholder key |
| `evals/EVALS.md` | Evals: results, what did not work, what is not proven yet |
| `evals/eval_set.csv` | 37 test cases and their results |
| `evals/voice_calls.md` | Voice call log |
| `scripts/` | Tool JSON generator and API contract check |
| `docs/` | Bolna setup and decision log |

## Setup

1. Copy `.env.example` to `.env` and add the class key.
2. Run `python scripts/build_tools.py`. It writes paste-ready tools to `local/`, which git ignores.
3. Run `python scripts/check_api.py` to check the API.
4. Follow `docs/bolna_setup.md`.

Python 3.10 or later. No packages to install.
