// Title: Find Pivot Index
            // Difficulty: Easy
            // Language: Python
            // Link: https://leetcode.com/problems/find-pivot-index/

            right_sum = total - left_sum - nums[i]

            if left_sum == right_sum:
                return i
            left_sum += nums[i]
        else:
            return -1 
