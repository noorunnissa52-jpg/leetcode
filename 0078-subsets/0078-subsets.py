class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = [[]]

        for i in nums:
            new_subsets = []

            for j in result:
                new_subsets.append(j + [i])

            result.extend(new_subsets)

        return result