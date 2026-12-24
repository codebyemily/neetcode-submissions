class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        
        for i in range(len(operations)):
            rec = operations[i]
            if rec.startswith("-"):
                if rec[1:].isdigit():
                    stack.append(int(rec))
            if rec.isdigit():
                stack.append(int(rec))
            elif rec == "+":
                stack.append(stack[-1] + stack[-2])
            elif rec == "C":
                stack.pop()
            elif rec == "D":
                stack.append(stack[-1] * 2)
            print(stack)
        return sum(stack)