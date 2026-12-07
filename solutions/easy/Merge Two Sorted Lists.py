// Title: Merge Two Sorted Lists
            // Difficulty: Easy
            // Language: Python
            // Link: https://leetcode.com/problems/merge-two-sorted-lists/

                curr.next = list2 
                list2 = list2.next
                curr = curr.next

        curr.next = list1 if list1 is not None else list2
        return dummy.next 
