##Two Sum
#Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
#You may assume that each input would have exactly one solution, and you may not use the same element twice.
#You can return the answer in any order.
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        self.nums=nums
        self.target=target
        final_result={}
        for i ,num in enumerate(nums):
            s= target-num
            if s  in final_result:
                return [final_result[s],i]
            final_result[num]=i
        return []
    


# Add Two Numbers
#You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.
#You may assume the two numbers do not contain any leading zero, except the number 0 itself.

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
         carry=0
         D=ListNode()
         current=D
         while l1 or l2 or carry:
            val1=l1.val if l1 else 0
            val2=l2.val if l2 else 0
            total=val1+val2+carry
            carry=total //10 
            current.next=ListNode(total%10)
            current=current.next
            if l1:l1=l1.next
            if l2:l2=l2.next
         return    D.next
    

#Longest Substring Without Repeating Characters

#Given a string s, find the length of the longest substring without repeating characters.

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
         return 0

        figure= set()
        max_len=0
        left=0
        for right in range(len(s)):
            while s[right] in figure:
             figure.remove(s[left])
             left+=1
            figure.add(s[right])
            total=right-left+1
            if total>max_len:
             max_len=total
        return max_len    


#Longest Palindromic Substring
# Given a string s, return the longest palindromic substring in s.
# A palindrome is a string that reads the same forward and backward (e.g., "aba" is a palindrome, "abc" is not).
class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return 0
        n=len(s)    
        start=0
        max_len=1
        for i in range(n):
          left=i
          right=i
         
          while left >=0 and right<n and s[left]==s[right]:
              if right-left+1>max_len:
                start=left
                max_len=right-left+1
              left-=1
              right+=1

          left=i
          right=i+1 

          while left >=0 and right<n and s[left]==s[right]:
              if right-left+1>max_len:
                start=left
                max_len=right-left+1
              left-=1
              right+=1   
              
        return s[start:start+max_len]    
