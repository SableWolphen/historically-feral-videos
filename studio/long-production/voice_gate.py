"""Fail-closed preflight for the NEW long-production queue only."""
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {
    "her": "7e116d045593af6f0cb9010b6aec642ae9a78228fed168f44be27ecb4d3081e3",
    "him": "b3f1a5087aaa8090567e34cdf8cf70bedb9c543c704f1c81359aeb34b0b068f6",
}

def main():
    intact = True
    for speaker, expected in EXPECTED.items():
        path = ROOT / "tools" / "hf" / "voices" / (speaker + ".wav")
        actual = sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        match = actual == expected
        print(f"{speaker}: {'reference matches' if match else 'MISSING OR CHANGED'}")
        intact &= match
    if not intact:
        print("BLOCKED: reference integrity failure", file=sys.stderr)
        return 2
    print("BLOCKED: references intact, but fresh narration not approved. See VOICE_GATE.md.", file=sys.stderr)
    return 3

if __name__ == "__main__":
    raise SystemExit(main())
