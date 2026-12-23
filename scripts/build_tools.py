"""Generate the Bolna tool JSON.

tools/*.json  safe to commit (placeholder key)
local/*.json  paste into Bolna (real key, git-ignored)
"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://api-production-ace1b4c4.up.railway.app/v1/airline"
PNR = {"type": "string", "description": "Same verified PNR as in get_booking."}

TOOLS = [
    ("get_booking", "GET", "bookings",
     "Call this first, as soon as the passenger has given both PNR and last name. It verifies them. "
     "Share no booking details before it succeeds. On BOOKING_NOT_FOUND ask them to spell both again, once only.",
     {"en": "Thank you so much. Just a moment while I look that up for you.",
      "hi": "बहुत धन्यवाद। एक पल दीजिए, मैं आपकी booking देख रही हूँ।"},
     {"pnr": {"type": "string", "description": "6-character PNR in capitals, no spaces, for example SB7K2P."},
      "last_name": {"type": "string", "description": "Surname only, for example Sharma. No first name or title."}}),
    ("get_alternative_flights", "GET", "alternatives",
     "Call this only after get_booking succeeded and status is cancelled. Offer only options with seats_left above 0.",
     {"en": "Let me see which other flights I can find for you.",
      "hi": "मैं आपके लिए दूसरी flights देख रही हूँ।"},
     {"pnr": PNR}),
    ("rebook_flight", "POST", "rebook",
     "Call this only after you named one exact flight, asked to book it, and the passenger said a clear yes. "
     "Never after 'maybe'. Never if refund_booking or rebook_flight already succeeded on this call.",
     {"en": "Of course. Just a moment while I request that seat for you.",
      "hi": "ज़रूर। एक पल दीजिए, मैं आपके लिए यह seat request कर रही हूँ।"},
     {"pnr": PNR,
      "option_id": {"type": "string", "description": "option_id of the confirmed flight, for example OPT-1."}}),
    ("refund_booking", "POST", "refund",
     "Call this only after the passenger declined every available flight and said a clear yes to a full refund. "
     "Never if rebook_flight or refund_booking already succeeded on this call.",
     {"en": "Of course, I understand. Just a moment while I request your refund.",
      "hi": "जी, मैं समझती हूँ। एक पल दीजिए, मैं आपका refund request कर रही हूँ।"},
     {"pnr": PNR}),
]


def load_key():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.startswith("MESA_API_KEY="):
                return line.split("=", 1)[1].strip()
    return os.environ.get("MESA_API_KEY", "")


def build(key):
    for name, method, path, description, filler, props in TOOLS:
        yield name, {
            "name": name,
            "description": description,
            "pre_call_message": filler,
            "parameters": {"type": "object", "properties": props, "required": list(props)},
            "key": "custom_task",
            "value": {
                "method": method,
                "param": {p: f"%({p})s" for p in props},
                "url": f"{BASE}/{path}",
                "api_token": f"Bearer {key}",
                "headers": {},
            },
        }


def write(folder, key):
    folder.mkdir(exist_ok=True)
    for name, tool in build(key):
        (folder / f"{name}.json").write_text(json.dumps(tool, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write(ROOT / "tools", "<MESA_API_KEY>")
    if load_key():
        write(ROOT / "local", load_key())
    print("Tool JSON written.")
