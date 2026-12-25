class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = deque()
        char_map = dict()
        char_map['('] = ')'
        char_map['{'] = '}'
        char_map['['] = ']'
        for c in s:
            if c in char_map.keys():
                stack.append(c)
            else:
                if stack and char_map[stack[-1]] == c:
                    stack.pop()
                else:
                    return False
        
        if not stack:
            return True
        else:
            return False
