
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
            pass

def next_great_brute(nums1, nums2):
    
    result = [-1] * len(nums1)
    hashmap_num1 = {num:index for index,num in enumerate(nums1)}  
    
    # we store the value, index in hashmap
    # so when looping in nums2 when we find element > nums1 value. We use that value of i to get nums1 position.
    
    for i in range(len(nums2)):
        if nums2[i] not in hashmap_num1:
            continue
        
        for j in range(i + 1, len(nums2)):
            if nums2[j] > nums2[i]:
                # nums2[i] is the same value inside nums1 so need to find next greater.
                
                index = hashmap_num1[nums2[i]]
                result[index] = nums2[j]
                break
            
    return result

print(next_great_brute([4,1,2], [1,3,4,2]))  # [-1, 3, -1]
print(next_great_brute([2,4], [1,2,3,4]))    # [3, -1]
# need to watch a tutorial of it....