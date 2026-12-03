from collections import defaultdict, deque
from typing import List


class Solution:
    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        total_groups = next_group

        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(set)
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_graph[prev_group]:
                    group_graph[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(num_nodes: int, graph: dict, indegree: List[int]) -> List[int]:
            queue = deque([i for i in range(num_nodes) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        queue.append(nei)
            return order if len(order) == num_nodes else []

        sorted_items = topo_sort(n, item_graph, item_indegree)
        if not sorted_items:
            return []

        sorted_groups = topo_sort(total_groups, group_graph, group_indegree)
        if not sorted_groups:
            return []

        grouped_items = defaultdict(list)
        for item in sorted_items:
            grouped_items[group[item]].append(item)

        result = []
        for g in sorted_groups:
            result.extend(grouped_items[g])

        return result
