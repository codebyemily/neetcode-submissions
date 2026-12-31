class Solution:
    def simplifyPath(self, path: str) -> str:
        parts = path.split('/')
        print(parts)

        stack = []

        for part in parts:
            if not part:
                continue
            print(f' part = {part}')
            if not part == ".":
                if part == ".." and stack:
                    stack.pop()
                else: # file/dir name
                    if part != "..":
                        stack.append("/" + part)
            if stack:
                print(stack[-1])
        return "".join(stack) if stack else "/"
