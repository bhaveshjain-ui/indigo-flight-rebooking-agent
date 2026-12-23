# Bolna setup

Starting values. Change them only when a test call shows a reason.

| Tab | Setting | Value |
|---|---|---|
| Agent | Welcome message | `prompt/welcome_message.txt` |
| Agent | Prompt | `prompt/system_prompt.md` |
| Agent | Hangup using prompt | On, `prompt/hangup_prompt.md` |
| Intelligence | Model | openai gpt-4.1-mini, temperature 0.2, 200 tokens per reply |
| Languages | Transcriber | deepgram nova-3, English. Keywords: IndiGo, PNR, Sharma, Gupta, Das |
| Languages | Voice | ElevenLabs, Indian English, fastest model offered |
| Engine | Words before interrupt | 2 |
| Engine | Endpointing | 400 ms, because callers pause while spelling a PNR |
| Engine | Hang up after silence | 20 seconds |
| Engine | Maximum call length | 420 seconds. The API default of 90 would cut calls off |
| Tools | Custom functions | The 4 files in `local/` |
| Tools | Transfer Call | See below |

Transfer Call description: "Call this when the passenger asks for a human, or when get_booking has returned BOOKING_NOT_FOUND twice. Call no other tool after it."
Pre-tool message: "Please stay on the line. I am connecting you to a colleague."
