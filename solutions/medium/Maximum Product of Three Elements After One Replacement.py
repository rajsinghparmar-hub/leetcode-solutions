// Title: Maximum Product of Three Elements After One Replacement
            // Difficulty: Medium
            // Language: Python
            // Link: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/


        for i in nums:
            ls.append(abs(i))
        ls.sort()
        largest_two = ls[-2:]
        answer = largest_two[0] * largest_two[1] * 100000
        return answer 
