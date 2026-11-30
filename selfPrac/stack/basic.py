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


# Designing a stack

class MinStack:
    
    def __init__(self):
        self.stack = []
        self.min_stack = []
    
    def push(self, value:int):
        self.stack.append(value)
        if not self.min_stack or self.min_stack[-1] >= value:
            self.min_stack.append(value)
        
    def pop(self) :
        cur_val = self.stack.pop()
        if self.min_stack[-1] == cur_val:
            self.min_stack.pop()
        return cur_val
    
    def top(self):
        return self.stack[-1]
    
    def getMin(self):
        return self.min_stack[-1]
    
obj = MinStack()
obj.push(-2)
obj.push(0)
obj.push(-3)

print(obj.getMin())  # -3
obj.pop()            # removes -3
print(obj.top())     # 0
print(obj.getMin())  # -2