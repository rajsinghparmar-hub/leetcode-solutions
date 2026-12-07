// Title: Evaluate Reverse Polish Notation
            // Difficulty: Medium
            // Language: Python
            // Link: https://leetcode.com/problems/evaluate-reverse-polish-notation/

                    x = int(float(left) / right)
                stack.append(x)

            else:
                stack.append(int(token))
        return stack[-1]
