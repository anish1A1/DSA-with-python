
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
print("Next Greater 1 optimal ")
def next_greater_for_nums1_val(nums1, nums2):
    result = [-1] * len(nums1)
    stack = []
    hash_nums1 = {value: index for index, value in enumerate(nums1)}
    
    for i in range(len(nums2)):
        current_value = nums2[i]
        while stack and current_value > stack[-1]:
            prev_value = stack.pop()
            index = hash_nums1[prev_value]
            result[index] = current_value
        
        if current_value in nums1:
            stack.append(current_value)
            
    return result

print(next_greater_for_nums1_val([4,1,2], [1,3,4,2]))  # [-1, 3, -1]
print(next_greater_for_nums1_val([2,4], [1,2,3,4]))    # [3, -1]


# retry
def next_greater1(nums1, nums2):
    result = [-1] * len(nums1)
    stack = []
    hash_nums1 = {value:index for index, value in enumerate(nums1)}
    
    for i in range(len(nums2)):
        current_value = nums2[i]
        while stack and current_value > stack[-1]:
            prev_value = stack.pop()
            index = hash_nums1[prev_value]
            result[index] = prev_value


        if current_value in stack:
            stack.append(current_value)

    return result

print("Next Greater 1 problem brute soln.")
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

# Time Complexity 0(nums1 * nums2)
# Space Complexity 0(nums1)

# Retry brute force next greater 1 problem.

def brute_next_greater_1(nums1, nums2):
    
    result = [-1] * len(nums1)
    hash_nums1 = {value:index for index, value in enumerate(nums1)}
    
    for i in range(len(nums2)):
        if nums2[i] not in nums1:
            continue
        
        for j in range(i+1, len(nums2)):
            if nums2[i] < nums2[j]:
                index = hash_nums1[nums2[i]]
                result[index] = nums2[j]
                break
    return result

print(brute_next_greater_1([4,1,2], [1,3,4,2]))  # [-1, 3, -1]
print(brute_next_greater_1([2,4], [1,2,3,4]))    # [3, -1]



# next greater temperature 

def dailyTemperature(temperature):
    stack = []
    result = [0] * len(temperature)
    
    for i in range(len(temperature)):
        while stack and temperature[i] > temperature[stack[-1]]:
            prev_index = stack.pop()
            result[prev_index] = i - prev_index
        
        stack.append(i)
    return result

# Example tests
print(dailyTemperature([73,74,75,71,69,72,76,73]))  
# Output: [1,1,4,2,1,1,0,0]
print(dailyTemperature([30,40,50,60]))  
# Output: [1,1,1,0]
print(dailyTemperature([30,60,90]))  
# Output: [1,1,0]




# Next Greater Element 2
# Circular Array.

def next_greater_2(nums):
    stack = []
    result = [-1] * len(nums)
    n = len(nums)
    
    for i in range(2 * n):
        num = nums[i % n]
        while stack and num > nums[stack[-1]]:
            indx = stack.pop()
            result[indx] = num
            break
        
        if i < n:
            stack.append(i)
            
    return result
print(next_greater_2([1,2,1]))

def next_greater_2_re(nums):
    result = [-1] * len(nums)
    stack = []
    n = len(nums)
    
    for i in range(2* n):
        num = nums[i % n]
        
        while stack and num > nums[stack[-1]]:
            prev_indx = stack.pop()
            result[prev_indx] = num
            
        if i < n:
            stack.append(i)
    return result

print(next_greater_2_re([1,2,1]))
