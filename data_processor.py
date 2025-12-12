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

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def load_numbers(file_path: str) -> List[float]:
    """
    Load numbers from a CSV file.

    Improvements:
    - Uses Path for safer file handling
    - Handles comma/semicolon-separated values
    - Ignores blank and invalid entries safely
    - Better logging and error handling
    """

    path = Path(file_path)

    if not path.exists():
        logging.error(f"File not found: {file_path}")
        return []

    nums: List[float] = []

    try:
        with path.open("r", encoding="utf-8") as f:
            reader = csv.reader(f)

            for row in reader:
                for value in row:
                    # Replace semicolons, split by comma
                    for part in value.replace(";", ",").split(","):
                        part = part.strip()
                        if not part:
                            continue

                        try:
                            nums.append(float(part))
                        except ValueError:
                            logging.warning(f"Skipping non-numeric value: {part}")

    except Exception as e:
        logging.error(f"Error reading file '{file_path}': {e}")
        return []

    logging.info(f"Loaded {len(nums)} numeric values.")
    return nums


def get_stats(numbers: List[float], round_digits: int = None) -> Dict[str, Any]:
    """
    Compute statistics for a list of numbers.

    Ensures error-free behavior even for empty lists.
    """

    if not numbers:  # safely handle empty input
        return {
            "count": 0,
            "mean": None,
            "median": None,
            "stdev": None,
            "max": None,
            "min": None
        }

    stats = {
        "count": len(numbers),
        "mean": statistics.mean(numbers),
        "median": statistics.median(numbers),
        "stdev": statistics.stdev(numbers) if len(numbers) > 1 else 0.0,
        "max": max(numbers),
        "min": min(numbers),
    }

    # Optional rounding
    if isinstance(round_digits, int):
        for key, value in stats.items():
            if isinstance(value, (int, float)):
                stats[key] = round(value, round_digits)

    return stats


def print_stats(stats: Dict[str, Any]) -> None:
    """Print statistics in a clean formatted manner."""
    print("\n📊 Statistics Report:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


def save_stats_to_file(stats: Dict[str, Any], output_path: str) -> None:
    """
    Save statistics dictionary to a JSON file.
    Uses proper json.dump formatting.
    """
    try:
        with open(output_path, "w", encoding="utf-8") as outfile:
            json.dump(stats, outfile, indent=2)
        logging.info(f"Statistics saved to {output_path}")
    except Exception as e:
        logging.error(f"Failed to write JSON to '{output_path}': {e}")


def main():
    """
    Main execution function.
    Includes robust handling of command-line arguments.
    """
    logging.info("Starting statistics processor...")

    file_path = sys.argv[1] if len(sys.argv) > 1 else "numbers.csv"

    numbers = load_numbers(file_path)
    stats = get_stats(numbers, round_digits=2)

    print_stats(stats)
    save_stats_to_file(stats, "stats_output.json")

    logging.info("Processing completed successfully.")


if __name__ == "__main__":
    main()
