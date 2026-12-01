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