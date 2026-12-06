import heapq

class Solution:
    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
        target = tuple(sorted(nums))

        start = tuple(nums)

        pq = [(0, start)]
        dist = {start: 0}

        while pq:
            curr_cost, arr = heapq.heappop(pq)

            if arr == target:
                return curr_cost

            if curr_cost > dist[arr]:
                continue

            for i in range(len(pre)):
                p = pre[i]

                new_arr = arr[:p][::-1] + arr[p:]
                new_cost = curr_cost + cost[i]

                if new_arr not in dist or new_cost < dist[new_arr]:
                    dist[new_arr] = new_cost
                    heapq.heappush(pq, (new_cost, new_arr))

        return -1