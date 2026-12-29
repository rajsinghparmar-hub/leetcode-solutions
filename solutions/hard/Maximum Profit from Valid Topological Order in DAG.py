// Title: Maximum Profit from Valid Topological Order in DAG
            // Difficulty: Hard
            // Language: Python
            // Link: https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/


                if (mask & need[i]) == need[i]:

                    new_mask = mask | (1 << i)

                    profit = dp[mask] + score[i] * pos

                    dp[new_mask] = max(dp[new_mask], profit)

        return dp[(1 << n) - 1]
