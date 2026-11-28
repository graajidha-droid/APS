from typing import List


class Solution:

  def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
    max_factor = max(factor for factor, _ in items)

    freq = [0] * (max_factor + 1)
    min_price = float("inf")
    for factor, price in items:
      freq[factor] += 1
      if price < min_price:
        min_price = price

    # For each factor d, count how many other items have a factor divisible by d
    mult_count = [0] * (max_factor + 1)
    for d in range(1, max_factor + 1):
      if freq[d] == 0:
        continue
      total_mults = 0
      for m in range(d, max_factor + 1, d):
        total_mults += freq[m]
      mult_count[d] = total_mults - 1

    # Only items with gain > 0 can provide free copies; sort by price ascending
    boosted = sorted(
        ((price, mult_count[factor]) for factor, price in items if mult_count[factor] > 0),
        key=lambda x: x[0],
    )

    rem = budget
    ans = 0

    for price, gain in boosted:
      if rem < price:
        break
      # Only worthwhile if 2 copies at `price` beats 2 copies at `min_price` (price < 2 * min_price)
      if price >= 2 * min_price:
        continue
      take = min(gain, rem // price)
      ans += take * 2
      rem -= take * price

    ans += rem // min_price
    return ans