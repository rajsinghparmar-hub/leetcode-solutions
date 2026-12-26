// Title: Toggle Light Bulbs
            // Difficulty: Easy
            // Language: Python
            // Link: https://leetcode.com/problems/toggle-light-bulbs/

        seen = set()

        for num in bulbs:
            if num in seen:
                seen.remove(num)
            else:
                seen.add(num)
        
        return sorted(seen)
