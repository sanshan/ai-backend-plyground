import argparse
from collections import defaultdict
import csv
import json
from typing import DefaultDict, TypedDict


class Statistics(TypedDict):
    total_events: int
    unique_users: int
    events_by_type: DefaultDict[str, int]


def get_csv_data_statistics(file_name: str) -> Statistics:
    statistics: Statistics = {
        "total_events": 0,
        "unique_users": 0,
        "events_by_type": defaultdict(int),
    }

    with open(file_name, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        unique_ids: set[str] = set()

        for row in reader:
            statistics["total_events"] += 1
            unique_ids.add(row["user_id"])
            statistics["events_by_type"][row["event_type"]] += 1

        statistics["unique_users"] = len(unique_ids)

    return statistics


def save_data_to_json_file(data: Statistics, file_name: str) -> None:
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze events from CSV file")
    parser.add_argument("--file_name", required=True, help="CSV file name")

    args = parser.parse_args()
    file_name: str = args.file_name

    result = get_csv_data_statistics(file_name)
    save_data_to_json_file(result, "stats.json")


if __name__ == "__main__":
    main()
