// Title: Longest Non-Decreasing Subarray After Replacing at Most One Element
            // Difficulty: Medium
            // Language: Python
            // Link: https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/


            if i > 0 and i < len(nums)-1:
                if nums[i-1] <= nums[i+1]:
                    max_count = max(max_count, left[i-1] + 
                    1 + right[i+1])

        return max_count
