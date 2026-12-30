class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hi = defaultdict(int)

        for i in range(1, len(nums) + 1):
            if target - nums[i-1] in hi:
                return [hi[target - nums[i-1]] - 1, i - 1]
            hi[nums[i-1]] = i
        return "chinese"
