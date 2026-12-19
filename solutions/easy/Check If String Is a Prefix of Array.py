// Title: Check If String Is a Prefix of Array
            // Difficulty: Easy
            // Language: Python
            // Link: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/

        for i in range(len(words)):
            result += words[i]

            if result == s:
                return True

            if len(result) > len(s):
                return False

        return False

