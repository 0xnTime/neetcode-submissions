class Solution:
    def isValid(self, s: str) -> bool:
        char_opening = ['(', '[', '{' ]

        arr = []

        for c in s:
            if c in char_opening:
                arr.append(c)
            else:
                if not arr:
                    return False
                match c:
                    case ")":
                        if arr[-1] == "(": 
                            arr.pop()
                            continue
                        else: 
                            return False
                    case "}":
                        if arr[-1] == "{": 
                            arr.pop()
                            continue
                        else:
                            return False
                    case "]":
                        if arr[-1] == "[": 
                            arr.pop()
                            continue 
                        else:
                            return False

        
        if not arr:
            return True
        return False 
