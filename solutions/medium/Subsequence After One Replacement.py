// Title: Subsequence After One Replacement
            // Difficulty: Medium
            // Language: Python
            // Link: https://leetcode.com/problems/subsequence-after-one-replacement/

        i1 = 0
        j = 0
        """
        i = 0

        used = False

        while i1 < len(s) and j < len(t):
            if s[i1] == t[j]:
                i1 += 1
            i1 = max(i1, i + 1)
