# LIFO 
#  -> Last in First Out

# Valid Paranthesis

def valid_parenthesis(s):
    
    values = {
        ')':'(',
        '}' : '{',
        ']': '['
    }
    stack = []
    
    for char in s:
        if char in values: 
            if not stack or stack[-1] != values[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
            
    return len(stack) == 0
s = "([)]"
s1 ="()[]{}"

print(valid_parenthesis(s =s))
print(valid_parenthesis(s =s1))
  
        
# retry

def valid_paranthesis_2(s):
    stack = []
    values = {
        ')':'(',
        '}' : '{',
        ']': '['
    }
    
    for char in s:
        if char in values:
            if not stack or stack[-1] != values[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    return len(stack) == 0
s = "([)]"
s1 ="()[]{}"

print(valid_paranthesis_2(s =s))
print(valid_paranthesis_2(s =s1))
  
# Another approach for this valid parenthesis

def check_parenthesis(s) :
    stack = []
    values = {
        ')':'(',
        '}' : '{',
        ']': '['
    }
    
    for char in s:
        if char in values.values():
            stack.append(char)
        else:
            if not stack:
                return False
            if stack[-1] != values[char]:
                return False
            stack.pop()
    return len(stack) == 0

s = "([)]"
s1 ="()[]{}"
# Always add the closing bracket and check the closing bracket has its opening bracket from dict.

print('\n')
print(check_parenthesis(s =s))
print(check_parenthesis(s =s1))


# Adjacent Duplicate Removal

def adj_removal(s):
    stack = []
    left = 0
    
    for char in s:
        if stack and stack[-1] == char:
            stack.pop()
        else:
            stack.append(char)
    return ''.join(stack)   

print(adj_removal("azxxzy"))
print(adj_removal("abbaca"))

# retry again

def adj_removal_2(s):
    stack = []
    
    for i in range(len(s)):
        if stack and stack[-1] == s[i]:
            stack.pop()
        else:
            stack.append(s[i])
            
    return ''.join(stack)
print(adj_removal_2("azxxzy"))
print(adj_removal_2("abbaca"))
