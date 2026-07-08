import json
from pathlib import Path
from math import ceil


SCRIPT_DIR = Path(__file__).resolve().parent
INPUT_FILE = SCRIPT_DIR / "logs" / "production_traces.jsonl"
OUTPUT_DIR = SCRIPT_DIR / "logs" / "daily_batches"
NUMBER_OF_DAYS = 10


def create_daily_batches():
    """
    Split production traces into simulated daily batches.

    The goal is to reproduce a production scenario where
    an application generates daily monitoring data.
    """

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"File not found: {INPUT_FILE}. "
            "Run generate_fake_production_logs.py first."
        )

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        traces = [json.loads(line) for line in f]

    if not traces:
        raise ValueError("No traces found in production log file.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    batch_size = ceil(len(traces) / NUMBER_OF_DAYS)

    for day in range(NUMBER_OF_DAYS):

        start = day * batch_size
        end = start + batch_size

        daily_traces = traces[start:end]

        if not daily_traces:
            break

        output_file = OUTPUT_DIR / f"day_{day + 1:02d}.jsonl"

        with open(output_file, "w", encoding="utf-8") as f:
            for trace in daily_traces:
                f.write(json.dumps(trace, ensure_ascii=False) + "\n")

        print(
            f"Created {output_file} "
            f"({len(daily_traces)} traces)"
        )


if __name__ == "__main__":
    create_daily_batches()