class Solution:
    def calPoints(self, operations: List[str]) -> int:
        x = 0
        new_stack = []
     
        for val in operations:
            if val == "D":
                first = new_stack[-1]
                new_stack.append(first * 2)
            elif val == "C":
                new_stack.pop()
            elif val == "+":
                num1 = new_stack[-1]
                num2 = new_stack[-2]
                added = num1 + num2
                new_stack.append(added)
            else:
                
                new_stack.append(int(val))
        return sum(new_stack)