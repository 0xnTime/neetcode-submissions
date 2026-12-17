class Deque:
    
    def __init__(self):
        self.arr = []
        self.n = 0;

    def isEmpty(self) -> bool:
        if self.n == 0:
            return True
        return False
        
    def append(self, value: int) -> None:
        self.arr.append(value)
        self.n += 1

    def appendleft(self, value: int) -> None:
        self.arr.insert(0, value)
        self.n += 1 
        
    def pop(self) -> int:
        if self.isEmpty():
            return -1
        tmp = self.arr.pop()
        self.n -= 1
        return tmp

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        tmp = self.arr[0] 
        self.arr.pop(0)
        self.n -= 1
        return tmp


