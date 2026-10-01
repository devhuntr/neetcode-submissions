class Solution:
    """
    For this function, I plan on using a Hash Set Length Method. 
    The point of this is to be the most efficent solution possible
    and it will be the simplest code. The efficency is O(n), because it goes
    through the list once and compares length
    """
    def hasDuplicate(self, nums: List[int]) -> bool:
       return len(set(nums)) < len(nums)