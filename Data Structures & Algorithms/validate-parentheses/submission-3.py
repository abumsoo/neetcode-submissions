class Solution:
    def isValid(self, s: str) -> bool:
        brack_map = { ')':'(', '}':'{', ']':'[' }
        stack = []

        for c in s:
            if c in brack_map:
                if not stack or stack.pop() != brack_map[c]:
                    return False
            else:
                stack.append(c)

        return True if not stack else False