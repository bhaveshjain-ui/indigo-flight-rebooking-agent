# Decision log

| Decision | Why |
|---|---|
| The opening says "an important update to your flight booking", not "cancelled" | The brief says to share nothing before verification. A cancellation is booking information. |
| The agent says it is a virtual assistant | The passenger should know they are not talking to a person. |
| Consent and "never both" rules sit in both the prompt and the tool descriptions | The API keeps no state: after a rebook, the booking still reads "cancelled" and a refund would still succeed. In production this check belongs in the backend. |
| Surname only is sent to get_booking | The API returns 404 for "Neha Sharma" and 200 for "Sharma". |
| Filler lines changed from the starter JSON | "I am moving you to that flight now" is untrue if the API then returns 409. "One moment while I request that seat" is always true. |
| Writes are not retried after an unclear failure | A blind retry could book or refund twice. |
| No promise of a text or email | The sandbox has no notify endpoint for this problem (checked in its OpenAPI list on 23 Dec 2026). |
| gpt-6-luna, not gpt-4.1-mini | Bolna retires gpt-4.1-mini on 31 Dec 2026. gpt-6-luna is on the $0.04 per minute rate, against $0.06 for gpt-4.1-mini. |
| The default hangup prompt was replaced | It ended calls when the goal "appears" achieved without confirmation, which could cut off the read-back. |
| Warmer prompt after the first voice call | The caller found the agent cold. It now asks instead of orders, says why it needs the PNR, and responds to feelings first. Verification and consent rules did not change. |
| Hindi added, one voice for both languages | Passengers may prefer Hindi. One voice means Asha does not change person mid-call. |
| Sarvam transcriber, not deepgram nova-3 | nova-3 heard "Kaushik" as "comic". Bolna's docs recommend Sarvam for Indian accents and mixed Hindi-English. |
| Four safety rules added (prompt v3) | Asha says she is an AI, sends emergencies to 112, uses only the verified PNR, and names the flight and PNR before a refund. |
| Callback rule (prompt v4) | A passenger who said "good night" got a goodbye with nothing settled. The agent now asks once for a better time and reads it back. The Callback time extraction stores it with the call. |
| Off-topic limit (prompt v5) | Three off-topic messages in a row bring a request to talk about the flight. A fourth ends the call kindly. Any message about the flight resets the count. |
| No seat selection on the call (prompt v5) | The API assigns the seat. Asha never offers a choice and only reads out the assigned seat after booking, as the assignment asks. |
| Three wrong tries end the call (prompt v6) | The assignment says transfer after two. We chose a third try, then the IndiGo helpline, so unverified callers do not take up staff time. |
| Support-team goodbye instead of a handover (prompt v10) | If a passenger asks for a person, or the agent cannot solve the issue, it says the support team will reach out and ends the call. The assignment expects a transfer here, so this is a deliberate change. Only emergencies are transferred. |
| Four messages with no progress end the call (prompt v6) | Repeated "I am sad" and "talk to me" kept a call open with no end. The agent still comforts first. |
| Wait longer for the caller (prompt v7) | On a voice call the agent spoke in every pause while the caller spelled the PNR. We accept slightly slower replies so callers can finish. |
| Read back a PNR given in pieces (prompt v8) | Speech recognition can write the digit 2 as "to". A quick check stops a wrong lookup. A PNR given clearly in one go skips it. |
| Ask before giving flight options (prompt v8) | Passengers get a moment to take in the bad news. If they say no, the agent offers a refund. |

## Known limits
- Nothing alerts a support team yet. A pilot must add a ticket or message when the agent promises a follow-up.
- After 5 seconds of silence Bolna plays a fixed line that offers to repeat the question. It cannot repeat the exact question by itself.
- Bolna does not hang up on a reply that follows a lookup. After three wrong tries the call closes on the next message or after 12 seconds of silence.
- Callback times are only noted. Nothing places the call automatically.
- The prompt enforces the consent rules. The API does not. On one voice call a refund went through without a clear yes. The prompt is now stricter, but a real system should also check consent in code.
- get_alternative_flights, rebook_flight and refund_booking check only the PNR, not the last name.
