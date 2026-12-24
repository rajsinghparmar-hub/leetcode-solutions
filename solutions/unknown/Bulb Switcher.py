// Title: Bulb Switcher
            // Difficulty: Unknown
            // Language: Python
            // Link: https://leetcode.com/problems/bulb-switcher/

class Solution(object):
    def bulbSwitch(self, n):
        """
        :type n: int
        :rtype: int
        """
        count = 0
        i = 1

        while i * i <= n:
            count += 1
            i += 1

