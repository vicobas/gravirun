"""Compare long runs from authorized reports.

Mirrors the anonymized FAQ example at https://gravirun.com/faq :
filter long runs, then compare finish pace and heart-rate change.
Recorded measurements and interpretation stay separate, and terrain
differences limit conclusions about improved fitness.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gravirun_mcp import GraviRunMCPClient


def main() -> None:
    client = GraviRunMCPClient()
    recent = client.call_tool("list_recent_workouts", {"limit": 20})
    print(json.dumps(recent, indent=2))
    print("Then call get_workout_report per workout_id and compare splits.")


if __name__ == "__main__":
    main()
