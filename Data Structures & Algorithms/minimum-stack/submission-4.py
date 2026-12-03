class MinStack:

    def __init__(self):
        self.stack = []
        self.minm = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minm or self.minm[-1] > val:
            self.minm.append(val)
        else:
            self.minm.append(self.minm[-1])

    def pop(self) -> None:
        self.stack.pop()
        self.minm.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minm[-1]
