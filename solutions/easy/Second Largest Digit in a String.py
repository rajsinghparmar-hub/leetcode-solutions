// Title: Second Largest Digit in a String
            // Difficulty: Easy
            // Language: Python
            // Link: https://leetcode.com/problems/second-largest-digit-in-a-string/

            if i.isdigit():
                digits.add(int(i))
        if len(digits)>=2:
            number = sorted(digits, reverse=True)
            return number[1]
        else:
            return -1

