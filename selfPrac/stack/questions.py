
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

