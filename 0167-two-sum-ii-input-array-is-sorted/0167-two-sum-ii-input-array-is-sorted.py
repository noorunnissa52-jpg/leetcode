class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left=0
        right=len(numbers)-1
        while left<right:
            act=numbers[left]+numbers[right]
            if act==target:
                return [left+1,right+1]
                break
            elif act<target:
                left+=1
            elif act>target:
                right-=1