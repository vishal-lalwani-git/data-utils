import csv
import statistics

def load_numbers(file_path):
    nums = []
    with open(file_path, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            for i in row:
                nums.append(float(i))
    return nums


def get_stats(numbers):
    return {
        "mean": statistics.mean(numbers),
        "median": statistics.median(numbers),
        "stdev": statistics.stdev(numbers) if len(numbers) > 1 else 0,
        "max": max(numbers),
        "min": min(numbers)
    }


def main():
    data = load_numbers("numbers.csv")
    stats = get_stats(data)
    print("Statistics:")
    print(stats)

if __name__ == "__main__":
    main()
