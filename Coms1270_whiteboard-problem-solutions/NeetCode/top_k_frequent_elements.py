# Ceylin Telli
# Date: 2025-08-04
# Lab #11 - Returns k most frequent elements in the list

from collections import Counter

def topKFrequent(nums, k):
    count = Counter(nums)
    return [item for item, freq in count.most_common(k)]

def main():
    test_cases = [
        ([1, 1, 1, 2, 2, 3], 2),
        ([1], 1),
        ([4, 1, -1, 2, -1, 2, 3], 2)
    ]

    for i, (nums, k) in enumerate(test_cases):
        print(f"Test {i+1}: nums={nums}, k={k} => {topKFrequent(nums, k)}")

if __name__ == "__main__":
    main()
