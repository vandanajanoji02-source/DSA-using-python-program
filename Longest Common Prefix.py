from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        prefix = strs[0]

        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]

                if prefix == "":
                    return ""

        return prefix


if __name__ == "__main__":
    solution = Solution()
    for words in (
        ["flower", "flow", "flight"],
        ["dog", "racecar", "car"],
    ):
        print(f"{words}: {solution.longestCommonPrefix(words)}")
