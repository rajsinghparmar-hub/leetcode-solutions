// Title: Count Fertile Pyramids in a Land
            // Difficulty: Hard
            // Language: Python
            // Link: https://leetcode.com/problems/count-fertile-pyramids-in-a-land/

                if grid[i][j] == 1:
                    dp[i][j] = 1

                    if i>0 and j > 0 and j<n-1:
                        dp[i][j] = 1+min(dp[i-1][j-1], dp[i-1][j], dp[i-1]
                        [j+1])
                    count += dp[i][j] - 1
        
        return count
