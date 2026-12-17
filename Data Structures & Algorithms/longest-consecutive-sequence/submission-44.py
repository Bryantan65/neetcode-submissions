class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        myset = set(nums)
        longest =0

        for num in nums:
            #check if its the start of a sequence
            if (num-1) not in myset:
                #start sequence counting?
                length =0
                while(num+length) in myset:
                    length+=1
                longest = max(longest, length)
        return longest
                