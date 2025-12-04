import csv
import statistics
import logging
from typing import List, Dict, Any

logging.basicConfig(level=logging.INFO)


def load_numbers(file_path: str) -> List[float]:
    """
    Loads numbers from a CSV file.
    Now includes: 
    - error handling
    - ignoring empty values
    """
    nums = []
    try:
        with open(file_path, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                for value in row:
                    value = value.strip()
                    if value:  # ignore empty strings
                        try:
                            nums.append(float(value))
                        except ValueError:
                            logging.warning(f"Skipping non-numeric value: {value}")
    except FileNotFoundError:
        logging.error(f"File not found: {file_path}")
        return []  # return empty instead of crashing

    return nums


def get_stats(numbers: List[float]) -> Dict[str, Any]:
    if not numbers:
        return {
            "mean": None,
            "median": None,
            "stdev": None,
            "max": None,
            "min": None
        }

    # Intentional small issue: recalculating length multiple times (inefficient)
    count = len(numbers)

    return {
        "count": count,
        "mean": statistics.mean(numbers),
        "median": statistics.median(numbers),
        "stdev": statistics.stdev(numbers) if count > 1 else 0,
        "max": max(numbers),
        "min": min(numbers)
    }


def print_stats(stats: Dict[str, Any]) -> None:
    """ New helper function to print stats """
    print("Statistics Report:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


def main():
    logging.info("Starting statistics processor...")

    data = load_numbers("numbers.csv")
    stats = get_stats(data)

    # Intentional small issue: calling print_stats even if data is empty
    print_stats(stats)

    logging.info("Processing completed.")


if __name__ == "__main__":
    main()
