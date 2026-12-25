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
                if len(stack) < 1:
                    return False
                temp = stack.pop()
                if char_map[temp] != c:
                    return False
        
        if len(stack) == 0:
            return True
        return False
