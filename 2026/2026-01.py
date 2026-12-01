import math
from collections import Counter

TEST = False
input_path = "./Inputs/2026-01-example.txt" if TEST else "./Inputs/2026-01.txt"


def main():
    # Solve task one
    with open(input_path, "r") as fin:
        ids = [int(line.strip()) for line in fin]
        counts = Counter(ids)
        # Sort the dict by values, so the first elements are the most common ones
        sorted_counts = dict(
            sorted(counts.items(), key=lambda item: item[1], reverse=True)
        )

        most_comme_ids = list(sorted_counts.keys())[0:3]

        print("Task one:")
        print(math.prod(most_comme_ids))

        # solve task two
        least_common_ids = list(sorted_counts)[-3:]
        print("\n\nTask two")
        print(math.prod(least_common_ids))


if __name__ == "__main__":
    main()
