// Title: Check if an Original String Exists Given Two Encoded Strings
            // Difficulty: Hard
            // Language: Python
            // Link: https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/

                            memo[(i, j, diff)] = True
                            return True

            memo[(i, j, diff)] = False
            return False

        return dfs(0, 0, 0)

