// Title: Sum of Subarray Ranges
            // Difficulty: Medium
            // Language: Python
            // Link: https://leetcode.com/problems/sum-of-subarray-ranges/


                smallest = min(smallest, nums[j])
                largest = max(largest, nums[j])

                range1 = largest - smallest 
                total += range1

        return total
