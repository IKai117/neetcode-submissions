class Solution:
    def rob(self, nums: List[int]) -> int:
        bag = []
        value = 0
        limit = False
        for i in range(len(nums)):
            if limit == False:
                bag.append(nums[i])
                value += nums[i]
                limit = True
            else:
                limit = False
        
        return value