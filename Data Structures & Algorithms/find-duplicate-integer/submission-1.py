class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        mp = {}
    

        for i in nums:
            if i not in mp:
                mp[i] = 0

            mp[i] += 1

        for i in mp:
            if mp[i] > 1:
                return i
            