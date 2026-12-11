class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # Earliest index in t where s[0..i] can end as a subsequence
        pref = [-1] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        # If full s matched in t, no replacement is needed
        if pref[-1] != -1:
            return True

        # Latest index in t where s[i..n-1] can start as a subsequence
        suff = [m] * n
        k = m - 1
        for i in range(n - 1, -1, -1):
            while k >= 0 and t[k] != s[i]:
                k -= 1
            if k < 0:
                break
            suff[i] = k
            k -= 1

        # Try replacing s[i] and verify at least one character slot in t remains between
        # the matched prefix s[0..i-1] and matched suffix s[i+1..n-1]
        for i in range(n):
            left_end = -1 if i == 0 else pref[i - 1]
            right_start = m if i == n - 1 else suff[i + 1]

            if left_end == -1 and i > 0:
                continue
            if right_start == m and i < n - 1:
                continue

            if left_end + 1 < right_start:
                return True

        return False