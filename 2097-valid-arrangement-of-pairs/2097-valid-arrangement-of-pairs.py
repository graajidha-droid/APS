from collections import defaultdict


class Solution:

  def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
    adj: dict[int, list[int]] = defaultdict(list)
    in_deg: dict[int, int] = defaultdict(int)
    out_deg: dict[int, int] = defaultdict(int)
    nodes: set[int] = set()

    for u, v in pairs:
      adj[u].append(v)
      out_deg[u] += 1
      in_deg[v] += 1
      nodes.add(u)
      nodes.add(v)

    # Start at the unique node with out_deg - in_deg == 1 if present
    start = pairs[0][0]
    for node in nodes:
      if out_deg[node] - in_deg[node] == 1:
        start = node
        break

    result: list[list[int]] = []

    def dfs(u: int) -> None:
      while adj[u]:
        v = adj[u].pop()
        dfs(v)
        result.append([u, v])

    dfs(start)
    result.reverse()
    return result