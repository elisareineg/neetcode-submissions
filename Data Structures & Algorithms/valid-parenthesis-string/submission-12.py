class Solution:
    def checkValidString(self, s: str) -> bool:
        stack_left = []
        stack_star = []

        for i, c in enumerate(s):
            if c == "(":
                stack_left.append(i)
            elif c == "*":
                stack_star.append(i)

            elif c == ")" and stack_left:
                stack_left.pop()
                
            elif c == ")" and stack_star:
                stack_star.pop()
            else:
                return False # no matching # 

        while stack_left and stack_star:
            left = stack_left.pop()
            star = stack_star.pop()
            if left > star: # left idx greater
                return False

        if stack_left and not stack_star:
            return False

        return True