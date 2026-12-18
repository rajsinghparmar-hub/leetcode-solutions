// Title: Minimum Cost to Divide Array Into Subarrays
            // Difficulty: Hard
            // Language: Python
            // Link: https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/

                num_sum = prefix_nums[j + 1]
                cost_sum = prefix_cost[j + 1] - prefix_cost
                [i]

                current = num_sum * cost_sum + dp[j + 1]
                ans = min(ans, current)

            dp[i] = ans + k * (prefix_cost[n] - prefix_cost
            [i])
        
        return dp[0]
