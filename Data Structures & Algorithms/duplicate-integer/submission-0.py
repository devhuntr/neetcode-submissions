class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = []
        for i in range(len(nums)):
            curr = nums[i]
            if curr in seen:
                return True
            else:
                seen.append(curr)
        return False

            