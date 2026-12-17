class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupeset=set()

        for num in nums:
            if num in dupeset:
                return True
            else:
                dupeset.add(num)
        return False

        