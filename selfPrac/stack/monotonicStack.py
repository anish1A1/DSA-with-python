# Next Greater Element to its right

def next_greater(arr):
    mon_stack = [-1] * len(arr)
    stack = []
    for i in range(len(arr)):
        while stack and arr[stack[-1]] < arr[i]:
            idx = stack.pop()
            mon_stack[idx] = arr[i]
        stack.append(i)
    return mon_stack

print(next_greater([2,1,2,4,3]))
print(next_greater([2,1,5,3,4]))
# Output: [4, 2, 4, -1, -1]


def next_greater_again(arr):
    mon_stack = [-1] * len(arr)
    stack = []
    
    for i in range(len(arr)):
        
        while stack and arr[stack[-1]] < arr[i]:
            idx = stack.pop()
            mon_stack[idx] = arr[i]
        stack.append(i)
    return mon_stack

print(next_greater_again([2,1,2,4,3]))

# Brute force of Next Greater

def brurte_next(arr):
    answer = [-1] * len(arr)
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[j] > arr[i]:
                answer[i] = arr[j]
                break
    return answer
print("Brute next is")
print(brurte_next([2,1,2,4,3]))

# Next Smaller Element

def next_smaller(arr):
    mon_stack = [-1] * len(arr)
    stack = []
    
    for i in range(len(arr)):
        while stack and arr[stack[-1]] > arr[i]:
            idx = stack.pop()
            mon_stack[idx] = arr[i]
        stack.append(i)
    return mon_stack

print(next_smaller([2,1,2,4,3]))


# Previous Greater Element

"""
ven an array, find the nearest greater element on the left side of every element.

Example:
arr = [15, 10, 18, 12, 4, 6, 2, 8]

Output:
[-1, 15, -1, 18, 12, 12, 6, 12]
"""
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

        if stack:
            mon_stack[i] = arr[stack[-1]]
        stack.append(i)
    return mon_stack
print(previous_greater([2,1,2,4,3]))
