// Title: Find All Groups of Farmland
            // Difficulty: Medium
            // Language: Python
            // Link: https://leetcode.com/problems/find-all-groups-of-farmland/


                    while right + 1 < n and land[i][right + 1] == 1:
                        right += 1
                    result.append([i, j, bottom, right])


                    for r in range(i, bottom + 1):
                        for c in range(j, right + 1):
                            land[r][c] = 0
        return result 
