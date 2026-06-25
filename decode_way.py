def numDecodings(self, s: str) -> int:
    if s[0] == "0":
        return 0

    prev_prev = 1
    prev = 1
    for i in range(1, len(s)):
        current = 0
        if s[i] != "0":
            current = prev

        two_digit = s[i - 1 : i + 1]
        if two_digit >= "10" and two_digit <= "26":
            current += prev_prev
        prev_prev = prev
        prev = current

    return prev

def printDecodeWays(s: str) -> None:
    result = numDecodings(None, s)
    print(f"Input: {s}")
    print(f"Number of ways to decode: {result}")
    print("\n" + "-"*30 + "\n")

if __name__ == "__main__":
    s = "0"
    printDecodeWays(s)  # Output: 0

    s = "1"
    printDecodeWays(s)  # Output: 1

    s = "06"
    printDecodeWays(s)  # Output: 0

    s = "10"
    printDecodeWays(s)  # Output: 1

    s = "27"
    printDecodeWays(s)  # Output: 1

    s = "226"
    printDecodeWays(s)  # Output: 3

    s = "11106"
    printDecodeWays(s)  # Output: 2

    s = "1006"
    printDecodeWays(s)  # Output: 0

    s = "203207"
    printDecodeWays(s)  # Output: 1

    s = "23407"
    printDecodeWays(s)  # Output: 0

    s = "230"
    printDecodeWays(s)  # Output: 0
