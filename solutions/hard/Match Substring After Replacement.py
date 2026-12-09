// Title: Match Substring After Replacement
            // Difficulty: Hard
            // Language: Python
            // Link: https://leetcode.com/problems/match-substring-after-replacement/

        target = 1 << (len(sub) - 1)

        for ch in s:
            state = ((state << 1) | 1) & mask.get(ch, 0)

            if state & target:
                return True

        return False

