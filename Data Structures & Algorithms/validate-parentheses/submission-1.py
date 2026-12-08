class Solution:
    def isValid(self, s: str) -> bool:
        brack_map = { ')':'(', '}':'{', ']':'[' }
        stack = []
        for c in s:
            if c in brack_map:
                if not stack:
                    return False
                if stack.pop() != brack_map[c]:
                    return False
            else:
                stack.append(c)

        return not stack