
# BaseBall Game


def baseball_game(ops):
    stack = []
    for i in range(len(ops)):
        
        if ops[i] == '+':
            value = stack[-1] + stack[-2]
            stack.append(value)
            
        elif ops[i] == 'C':
            if stack:
                stack.pop()
        elif ops[i] == 'D':
            value = 2 * stack[-1]
            stack.append(value)
        else:
            stack.append(int(ops[i]))
    return sum(stack)
print(baseball_game(["5","2","C","D","+"]))

# BackSpaceString Comparison

def backspace(s, t):
    stack_s = []
    stack_t = []
    
    for ch in s:
        if ch == '#':
            if stack_s:
                stack_s.pop()
        else:
            stack_s.append(ch)
    
    for ch in t:
        if ch == '#':
            if stack_t:
                stack_t.pop()
        else:
            stack_t.append(ch)
    
    return stack_t == stack_s

# Example tests
print(backspace("ab#c", "ad#c"))   # True
print(backspace("ab##", "c#d#"))   # True
print(backspace("a#c", "b"))       # False

# Next Greater Element 1

def next_greater_for_nums1_val(nums1, nums2):
    stack = []
    i,j = 0,0
    
    while i < len(nums1) and j < len(nums2):
        if nums1[i] == nums2[j]:
    

def next_great_brute(nums1, nums2):
    stack = [-1] * len(nums1)
    value1 = {val:id for id,val in enumerate(nums1)}
    
    for i in range(len(nums2)):
        if nums2[i] not in value1:
            continue
        for j in range(i+ 1, len(nums2)):
            if nums1[i] >nums2[j]:
                idx = value1[nums2[i]]
                    
                    
    pass
# need to watch a tutorial of it....