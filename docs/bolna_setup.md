# Bolna setup

These are the values in the live agent. Rate shown by Bolna: $0.04 per minute.

| Tab | Setting | Value |
|---|---|---|
| Agent | Welcome message | `prompt/welcome_message.txt` |
| Agent | Prompt | `prompt/system_prompt.md` |
| Agent | Hangup using prompt | On, `prompt/hangup_prompt.md` |
| Intelligence | Model | openai gpt-6-luna, low verbosity, low reasoning effort, 250 tokens per reply |
| Languages | Languages | English (default) and Hindi. Switches when requested or auto detected |
| Languages | Hand-in line | English: "Of course, let's continue in English." Hindi: "जी ज़रूर, हम हिंदी में बात करते हैं।" |
| Languages | Transcriber | sarvam saaras:v4 for both languages. Keywords: IndiGo, PNR, refund, rebook and common surnames. Context hint: callers slowly spell a six-character PNR |
| Languages | Voice | ElevenLabs Eleven v4 Turbo, "Kanika - Friendly, Inviting and Smooth" for both languages, buffer 40 |
| Engine | Words before interrupt | 2 |
| Engine | Linear delay | 1500 ms. Gives callers time to finish; adds some delay to replies |
| Engine | User online detection | After 5 seconds of silence: "Sorry, I didn't hear you. Shall I repeat my question?" Same line in Hindi |
| Engine | Endpointing | 400 ms. Bolna says this does not apply to saaras:v4, which detects the end of a turn itself |
| Engine | Hang up after silence | 20 seconds |
| Engine | Maximum call length | 420 seconds. The API default of 90 would cut calls off |
| Extractions | Callback, model GPT 6 Luna | `Callback time`, free text: the day and time in the passenger's words, "declined" or "none" |
| Tools | Custom functions | The 4 files in `local/` |
| Tools | Transfer Call | See below |

Transfer Call description: "Call this only after get_booking has succeeded and the passenger has asked for a person or said yes to speaking to a colleague. Two exceptions without verification: a medical or safety emergency, or the booking system is not working. Never call it because the PNR or last name was wrong, for small talk, or for seat choice. Call no other tool after it."
Pre-tool message: "Please stay on the line. I am connecting you to a colleague."
