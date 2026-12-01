class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result = []

        def find(start, arr):

            if len(arr) == k:
                result.append(arr[:])
                return

            for i in range(start, n + 1):
                arr.append(i)
                find(i + 1, arr)
                arr.pop()

        find(1, [])

        return result