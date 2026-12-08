// Title: Invert Binary Tree
            // Difficulty: Easy
            // Language: Python
            // Link: https://leetcode.com/problems/invert-binary-tree/

        self.invertTree(root.left)

        root.left , root.right = root.right , root.left 

        

        self.invertTree(root.right)


        return root  
