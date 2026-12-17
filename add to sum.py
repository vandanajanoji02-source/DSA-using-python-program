class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for index, number in enumerate(nums):
            complement = target - number
            if complement in seen:
                return [seen[complement], index]
            seen[number] = index

        return []


if __name__ == "__main__":
    numbers = [2, 7, 11, 15]
    target = 9

    result = Solution().twoSum(numbers, target)
    if result:
        print(f"Indices: {result}")
    else:
        print("No pair found.")
