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

## Known limits
- The prompt enforces the consent rules. The API does not.
- get_alternative_flights, rebook_flight and refund_booking check only the PNR, not the last name.
