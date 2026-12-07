class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:
            if hamsters[i] == "H":
                if i + 1 < n and hamsters[i + 1] == ".":
                    buckets += 1
                    # Bucket at i + 1 feeds both i and (if present) i + 2
                    if i + 2 < n and hamsters[i + 2] == "H":
                        i += 3
                    else:
                        i += 2
                elif i - 1 >= 0 and hamsters[i - 1] == ".":
                    buckets += 1
                    i += 1
                else:
                    return -1
            else:
                i += 1

        return buckets