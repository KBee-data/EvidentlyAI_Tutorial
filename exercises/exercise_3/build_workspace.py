from pathlib import Path
import json

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset, DataSummaryPreset


SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_DIR = SCRIPT_DIR / "logs" / "daily_batches"
WORKSPACE_DIR = SCRIPT_DIR / "horragor_monitoring"


def load_jsonl(path: Path) -> pd.DataFrame:
    """
    Load a JSONL trace file into a Pandas DataFrame.
    """

    with open(path, "r", encoding="utf-8") as f:
        data = [json.loads(line) for line in f]

    return pd.DataFrame(data)


def build_monitoring_workspace():
    """
    Generate Evidently snapshots for each simulated production day.

    Each snapshot represents the state of the RAG agent
    during one production period.
    """

    if not INPUT_DIR.exists():
        raise FileNotFoundError(
            "Daily batches not found. Run split_logs.py first."
        )

    WORKSPACE_DIR.mkdir(exist_ok=True)

    daily_files = sorted(INPUT_DIR.glob("day_*.jsonl"))

    if not daily_files:
        raise ValueError("No daily JSONL files found.")

    for daily_file in daily_files:

        print(f"Processing {daily_file.name}")

        df = load_jsonl(daily_file)

        report = Report(
            metrics=[
                DataSummaryPreset(),
                DataDriftPreset(),
            ]
        )

        snapshot = report.run(
            current_data=df
        )

        snapshot_path = WORKSPACE_DIR / f"{daily_file.stem}.json"

        snapshot.save(str(snapshot_path))

        print(
            f"Saved snapshot: {snapshot_path}"
        )


if __name__ == "__main__":
    build_monitoring_workspace()