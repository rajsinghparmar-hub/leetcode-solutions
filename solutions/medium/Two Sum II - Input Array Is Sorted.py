// Title: Two Sum II - Input Array Is Sorted
            // Difficulty: Medium
            // Language: Python
            // Link: https://leetcode.com/problems/two-sum-ii---input-array-is-sorted/

                return (l+1,r+1)
            elif nums[l] + nums[r] > target:
                r -= 1
            else:
                l += 1

