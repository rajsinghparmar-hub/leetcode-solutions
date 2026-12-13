// Title: Replace All Digits with Characters
            // Difficulty: Easy
            // Language: Python
            // Link: https://leetcode.com/problems/replace-all-digits-with-characters/

        for i in range(len(s)):
            if i % 2 == 0:
                result += s[i]

            else:
                result += chr(ord(s[i-1]) + int(s[i]))
        return result 

