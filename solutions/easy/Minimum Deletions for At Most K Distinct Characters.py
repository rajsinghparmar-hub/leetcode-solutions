// Title: Minimum Deletions for At Most K Distinct Characters
            // Difficulty: Easy
            // Language: Python
            // Link: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

            return 0

        else:
            frequencies = list(freq.values())
            frequencies.sort()
            deletion = 0 
            for i in range(count - k):
                deletion += frequencies[i]
            return deletion 
