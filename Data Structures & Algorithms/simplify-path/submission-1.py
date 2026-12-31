class Solution:
    def simplifyPath(self, path: str) -> str:
        parts = path.split('/')
        stack = []

        for part in parts:
            if not part:
                continue
            print(f' part = {part}')
            if not part == ".":
                if part == "..":
                    if stack: 
                        stack.pop()
                else: # file/dir name
                    stack.append("/" + part)
        return "".join(stack) if stack else "/"
