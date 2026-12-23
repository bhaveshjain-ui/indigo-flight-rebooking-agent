# Bolna setup

These are the values in the live agent. Rate shown by Bolna: $0.04 per minute.

| Tab | Setting | Value |
|---|---|---|
| Agent | Welcome message | `prompt/welcome_message.txt` |
| Agent | Prompt | `prompt/system_prompt.md` |
| Agent | Hangup using prompt | On, `prompt/hangup_prompt.md` |
| Intelligence | Model | openai gpt-6-luna, low verbosity, low reasoning effort, 250 tokens per reply |
| Languages | Transcriber | deepgram nova-3, English. Keywords: IndiGo, PNR, refund, rebook and common surnames |
| Languages | Voice | ElevenLabs Eleven Turbo v2.5, Damini (calm customer care agent) |
| Engine | Words before interrupt | 2 |
| Engine | Linear delay | 300 ms (Bolna default) |
| Engine | Endpointing | 400 ms, because callers pause while spelling a PNR |
| Engine | Hang up after silence | 20 seconds |
| Engine | Maximum call length | 420 seconds. The API default of 90 would cut calls off |
| Tools | Custom functions | The 4 files in `local/` |
| Tools | Transfer Call | See below |

Transfer Call description: "Call this when the passenger asks for a human, or when get_booking has returned BOOKING_NOT_FOUND twice. Call no other tool after it."
Pre-tool message: "Please stay on the line. I am connecting you to a colleague."
