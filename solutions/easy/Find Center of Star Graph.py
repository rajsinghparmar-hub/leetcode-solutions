// Title: Find Center of Star Graph
            // Difficulty: Easy
            // Language: Python
            // Link: https://leetcode.com/problems/find-center-of-star-graph/

        """
        :type edges: List[List[int]]
        :rtype: int
        """
        a = edges[0][0]
        b = edges[0][1]

        if a == edges[1][0] or a == edges[1][1]:
            return a 
        else:
            return b
