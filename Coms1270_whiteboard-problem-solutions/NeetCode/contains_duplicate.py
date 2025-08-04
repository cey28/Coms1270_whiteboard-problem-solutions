# Ceylin Telli
# Date: 2025-08-04
# Lab #11 - Checks if any value appears more than once

def containsDuplicate(nums):
    return len(set(nums)) != len(nums)

def main():
    test_cases = [
        [1, 2, 3, 4],
        [1, 2, 3, 1],
        [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
    ]

    for i, nums in enumerate(test_cases):
        print(f"Test {i+1}: {nums} => {containsDuplicate(nums)}")

if __name__ == "__main__":
    main()
