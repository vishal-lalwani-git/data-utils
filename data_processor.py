# stats_processor.py
"""
A utility script to load numbers from CSV, compute statistics,
and export the results to a JSON file.
"""

import csv
import statistics
import logging
from typing import List, Dict, Any
import sys
import json
from pathlib import Path

logging.basicConfig(level=logging.INFO)


def load_numbers(file_path: str) -> List[float]:
    """
    Load numbers from a CSV file.

    Improvements:
    - Uses Path for safer file handling
    - Handles comma/semicolon-separated values
    - Ignores blank and invalid entries safely
    - Better logging messages
    """
    path = Path(file_path)
    if not path.exists():
        logging.error(f"❌ File not found: {file_path}")
        return []

    nums = []
    try:
        with path.open("r", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                for value in row:
                    for part in value.replace(";", ",").split(","):
                        part = part.strip()
                        if not part:
                            continue
                        try:
                            nums.append(float(part))
                        except ValueError:
                            logging.warning(f"⚠️ Skipping non-numeric value: {part}")
    except Exception as e:
        logging.error(f"❌ Error reading file: {e}")
        return []

    logging.info(f"📥 Loaded {len(nums)} numbers.")
    return nums


def get_stats(numbers: List[float], round_digits: int = None) -> Dict[str, Any]:
    """
    Compute basic statistics from a list of numbers.

    Improvements:
    - Cleaner, DRY code
    - Validates input list
    """
    if not numbers:
        return {key: None for key in ["count", "mean", "median", "stdev", "max", "min"]}

    stats = {
        "count": len(numbers),
        "mean": statistics.mean(numbers),
        "median": statistics.median(numbers),
        "stdev": statistics.stdev(numbers) if len(numbers) > 1 else 0.0,
        "max": max(numbers),
        "min": min(numbers),
    }

    if round_digits is not None:
        for k, v in stats.items():
            if isinstance(v, (int, float)):
                stats[k] = round(v, round_digits)

    return stats


def print_stats(stats: Dict[str, Any]) -> None:
    """Pretty print statistics."""
    print("\n📊 Statistics Report:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


def save_stats_to_file(stats: Dict[str, Any], output_path: str) -> None:
    """
    Save the computed statistics to a JSON file.

    Improvements:
    - Uses json.dump instead of json.dumps
    - Better safety and logging
    """
    try:
        with open(output_path, "w", encoding="utf-8") as outfile:
            json.dump(stats, outfile, indent=2)
        logging.info(f"💾 Stats saved to {output_path}")
    except Exception as e:
        logging.error(f"❌ Failed to save stats: {e}")


def main():
    """
    Main program runner.
    Improvements:
    - Removes unused variables
    - Clear step-by-step logs
    """
    logging.info("🚀 Starting statistics processor...")

    file_path = sys.argv[1] if len(sys.argv) > 1 else "numbers.csv"

    numbers = load_numbers(file_path)
    stats = get_stats(numbers, round_digits=2)

    print_stats(stats)
    save_stats_to_file(stats, "stats_output.json")

    logging.info("✅ Processing completed successfully.")


if __name__ == "__main__":
    main()
