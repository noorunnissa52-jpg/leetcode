class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        unique=[]
        for i in nums:
            if unique.count(i)<2:
                unique.append(i)
        for i in range(len(unique)):
            nums[i]=unique[i]
        return len(unique)