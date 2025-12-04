# This code is to to process the data
# Adding a comment to test the agent

import csv
import statistics
import logging
from typing import List, Dict, Any
import sys
import json

logging.basicConfig(level=logging.INFO)


def load_numbers(file_path: str) -> List[float]:
    """
    Loads numbers from a CSV file.
    Updates:
    - handles comma or semicolon separated values
    - logs number of values loaded
    """
    nums = []
    try:
        with open(file_path, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                for value in row:
                    # Allow both comma and semicolon separated numbers
                    for part in value.replace(";", ",").split(","):
                        part = part.strip()
                        if part:
                            try:
                                nums.append(float(part))
                            except ValueError:
                                logging.warning(f"Skipping non-numeric value: {part}")
    except FileNotFoundError:
        logging.error(f"File not found: {file_path}")
        return []

    logging.info(f"Loaded {len(nums)} numbers.")
    return nums


def get_stats(numbers: List[float], round_digits: int = None) -> Dict[str, Any]:
    if not numbers:
        return {
            "mean": None,
            "median": None,
            "stdev": None,
            "max": None,
            "min": None
        }

    count = len(numbers)
    mean_val = statistics.mean(numbers)   # repeated computation (intentional)
    median_val = statistics.median(numbers)

    stats = {
        "count": count,
        "mean": mean_val,
        "median": median_val,
        "stdev": statistics.stdev(numbers) if count > 1 else 0,
        "max": max(numbers),
        "min": min(numbers)
    }

    # Optional rounding
    if round_digits is not None:
        for key in ["mean", "median", "stdev", "max", "min"]:
            if stats[key] is not None:
                stats[key] = round(stats[key], round_digits)

    return stats


def print_stats(stats: Dict[str, Any]) -> None:
    print("Statistics Report:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


def save_stats_to_file(stats: Dict[str, Any], output_path: str) -> None:
    """Save stats to JSON file. (Contains intentional bad practice)."""
    try:
        with open(output_path, "w") as outfile:
            # Intentional issue: using json.dumps inside dump
            outfile.write(json.dumps(stats))
        logging.info(f"Stats saved to {output_path}")
    except Exception as e:  # overly broad exception (intentional)
        logging.error(f"Failed to save stats: {e}")


def main():
    # Intentional unused variable
    unused_flag = True

    logging.info("Starting statistics processor...")

    # Use command line argument or fallback
    file_path = sys.argv[1] if len(sys.argv) > 1 else "numbers.csv"

    data = load_numbers(file_path)
    stats = get_stats(data, round_digits=2)

    print_stats(stats)

    # New feature: Save stats to file
    save_stats_to_file(stats, "stats_output.json")

    logging.info("Processing completed.")


if __name__ == "__main__":
    main()
