"""
Given an array, for each element find the previous greater element to its left.

If none exists, return -1 for that position.

Example:  
Input: [2, 1, 2, 4, 3]  
Output: [-1, 2, -1, -1, 4]
"""

def brute_prev_great(arr):
    ans = [-1] * len(arr)
    
    for i in range(len(arr)):
        for j in range(i-1, -1, -1):
            if arr[j] > arr[i]:
                ans[i] = arr[j]
                break
    return ans
print("Previous Greater")
print(brute_prev_great([2,1,2,4,3]))

def previous_greater(arr):
    stack = []
    mon_stack = [-1] * len(arr)
    
    for i in range(len(arr)):
        
        while stack and arr[stack[-1]] <= arr[i]:
            stack.pop()
        # if any smaller element found till the biggest one, remove them
        
        if stack:
            mon_stack[i] = arr[stack[-1]]
        stack.append(i)
    return mon_stack
print(previous_greater([2,1,2,4,3]))


# Brute force approach

def brute_prev_small(arr):
    ans = [-1] * len(arr)
     
    for i in range(len(arr)):
        for j in range( i - 1, -1, -1):
            if arr[j] < arr[i]:
                ans[i] = arr[j]
                break
    return ans

print("prev Smaller")
print(brute_prev_small([2,1,2,4,3]))


def prev_smaller(arr):
    stack = []
    mon_stack = [-1] * len(arr)
    
    for i in range(len(arr)):
        
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()
        if stack:
            mon_stack[i] = arr[stack[-1]]
        stack.append(i)
    return mon_stack
print(prev_smaller([2,1,2,4,3]))



"""
both smaller and greater are similar.

Notice: Since there is no previous of first element it always will be -1

Previous Greater Element (Monotonic Stack)
Problem

For every element, find the nearest greater element on its left.

Example:

arr = [2,1,2,4,3]

Output:
[-1,2,-1,-1,4]

Brute Force Idea

For each element:

for i:
    go left (i-1 -> 0)
    first greater element = answer
    because we check the previous so, i-1, and till end so, -1, -1.

Code pattern:

for i in range(len(arr)):
    for j in range(i-1, -1, -1):
        if arr[j] > arrans[i] = arr[j]
            break

Complexity
Time: O(n²)
Space: O(1)
break because we need to find first prev. greater

Optimized Approach (Monotonic Decreasing Stack)
Observation

For current element arr[i]:

If stack top is smaller or equal,

stack_top <= arr[i]


it can never be the previous greater element for current or future elements.

So remove it.

Algorithm

For each element:

Step 1: Remove useless elements
while stack and arr[stack[-1]] <= arrstack.pop()

Step 2: Find answer

If stack exists:

ans[i] = arr[stack[-1]]


Else:

ans[i] = -1

Step 3: Push current index
stack.append(i)

Code
def previous_greater(arr):
    stack = []
    ans = [-1] * len(arr)

    for i in range(len(arr)):

        while stack and arr[stack[-1]] <= arrstack.pop()

        if stack:
            ans[i] = arr[stack[-1]]

        stack.append(i)

    return ans

Why it Works

The stack always maintains elements in:

Decreasing Order


Example:

Top
1
2
5


or

[5,2,1]


So after removing smaller elements, the stack top is automatically the nearest greater element on the left.

Complexity

Each element:

Push -> once
Pop  -> once


Therefore:

Time: O(n)
Space: O(n)

Interview Pattern
Previous Greater
while stack and arr[stack[-1]] <= arrstack.pop()

Previous Smaller
while stack and arr[stack[-1]] >= arrstack.pop()

Rule to Remember
Previous Problems:
Current element asks stack for answer.

Next Problems:
Current element gives answer to waiting elements.


This one line is the entire monotonic stack intuition and helps solve Previous Greater, Previous Smaller, Next Greater, and Next Smaller. 🚀
"""