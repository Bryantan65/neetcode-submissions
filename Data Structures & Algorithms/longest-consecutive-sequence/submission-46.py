class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        myset = set(nums)
        res=0

        for n in myset:
            if n-1 not in myset:
                start = n
                counter =1
                while start+1 in myset:
                    start+=1
                    counter+=1
                res =  max(res,counter)
        return res
