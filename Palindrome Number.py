class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        original = x
        reverse = 0

        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x //= 10

        return original == reverse


if __name__ == "__main__":
    solution = Solution()
    for number in (121, -121, 10):
        print(f"{number}: {solution.isPalindrome(number)}")
