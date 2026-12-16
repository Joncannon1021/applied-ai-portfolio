"""Synthetic, non-financial example for public portfolio use."""
import json
from pathlib import Path

def decide(reading):
    return "inspect" if reading["temperature"] > 80 else "normal"

def main():
    path = Path(__file__).with_name("synthetic_events.jsonl")
    readings = [{"temperature": t} for t in (72, 85, 79, 91)]
    records = [{"sequence": i, "input": r, "decision": decide(r)}
               for i, r in enumerate(readings, 1)]
    path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
    replay = [json.loads(line) for line in path.read_text().splitlines()]
    mismatches = sum(decide(r["input"]) != r["decision"] for r in replay)
    assert mismatches == 0
    print(f"Synthetic replay: {len(replay)} events, {mismatches} mismatches")

if __name__ == "__main__":
    main()
