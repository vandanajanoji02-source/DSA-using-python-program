class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ")": "(",
            "}": "{",
            "]": "[",
        }

        for ch in s:
            if ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    return False
            elif ch in "([{":
                stack.append(ch)
            else:
                return False

        return not stack


if __name__ == "__main__":
    solution = Solution()
    for text in ("()", "()[]{}", "(]", "([)]", "{[]}"):
        print(f'{text}: {solution.isValid(text)}')
