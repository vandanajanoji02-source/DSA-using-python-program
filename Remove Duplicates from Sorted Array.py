class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0

        k = 1

        for i in range(1, len(nums)):
            if nums[i] != nums[k - 1]:
                nums[k] = nums[i]
                k += 1

        return k


if __name__ == "__main__":
    nums = [1, 1, 2, 2, 2, 3]
    k = Solution().removeDuplicates(nums)
    print(f"Length: {k}, unique elements: {nums[:k]}")
