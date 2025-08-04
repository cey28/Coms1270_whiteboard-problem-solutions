# Ceylin Telli
# Date: 2025-08-04
# Lab #11 - Checks if one string is an anagram of another

def isAnagram(s, t):
    return sorted(s) == sorted(t)

def main():
    test_cases = [
        ("anagram", "nagaram"),
        ("rat", "car"),
        ("listen", "silent")
    ]

    for i, (s, t) in enumerate(test_cases):
        print(f"Test {i+1}: '{s}' vs '{t}' => {isAnagram(s, t)}")

if __name__ == "__main__":
    main()
