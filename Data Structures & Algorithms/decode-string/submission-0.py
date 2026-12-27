class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        currnum = 0
        currstr = ""
        for char in s:
            if char.isdigit():
                currnum = currnum * 10 + int(char)
            elif char == '[':
                stack.append((currstr, currnum))
                currnum = 0
                currstr = ""
            elif char == ']':
                prevstr, num = stack.pop()
                currstr = prevstr + num * currstr
            else:
                currstr += char
        return currstr