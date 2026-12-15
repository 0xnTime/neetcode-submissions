class Solution:
    def calPoints(self, operations: List[str]) -> int:
        arr = []

        for i in range(len(operations)):
            match operations[i]:
                case "+":
                    arr.append(int(arr[-1]) + int(arr[-2]))
                case "D":
                    arr.append(int(arr[-1]) * 2)
                case "C":
                    arr.pop()
                case _:
                    arr.append(int(operations[i]))

        return sum(arr) 
