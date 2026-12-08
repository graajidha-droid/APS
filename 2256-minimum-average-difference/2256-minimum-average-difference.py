class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0

        min_diff = float("inf")
        best_index = 0

        for i, num in enumerate(nums):
            prefix_sum += num
            left_avg = prefix_sum // (i + 1)

            right_count = n - i - 1
            if right_count > 0:
                right_avg = (total_sum - prefix_sum) // right_count
            else:
                right_avg = 0

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                best_index = i
                if min_diff == 0:
                    return best_index

        return best_index