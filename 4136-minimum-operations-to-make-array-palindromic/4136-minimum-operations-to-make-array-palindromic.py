class Solution:
    def minOperations(self, nums: list[int]) -> int:
        parent = {}

        def find(x):
            if x not in parent:
                parent[x] = x

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        ans = 0
        n = len(nums)

        for i in range(n // 2):
            a = find(nums[i])
            b = find(nums[n - 1 - i])

            if a != b:
                parent[a] = b
                ans += 1

        return ans