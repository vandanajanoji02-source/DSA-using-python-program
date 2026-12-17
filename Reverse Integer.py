class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0

        while x > 0:
            digit = x % 10
            rev = rev * 10 + digit
            x //= 10

        rev *= sign

        if rev < -(2**31) or rev > (2**31) - 1:
            return 0

        return rev


if __name__ == "__main__":
    solution = Solution()
    for number in (123, -123, 120, 1534236469):
        print(f"{number}: {solution.reverse(number)}")
