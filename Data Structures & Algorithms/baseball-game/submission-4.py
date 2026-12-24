class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        
        for i in range(len(operations)):
            rec = operations[i]
            if rec == "+":
                stack.append(stack[-1] + stack[-2])
            elif rec == "C":
                stack.pop()
            elif rec == "D":
                stack.append(stack[-1] * 2)
            else:
                stack.append(int(rec))
        return sum(stack)