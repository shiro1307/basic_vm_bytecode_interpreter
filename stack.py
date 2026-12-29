class Stack:

    def __init__(self, size):
        self.buf = [0 for _ in range(size)]
        self.sp = -1

    def push(self, number):
        if self.sp >= len(self.buf)-1:
            raise(RuntimeError("Stack overflow"))
        self.sp += 1
        self.buf[self.sp] = number

    def pop(self):
        if self.sp < 0:
            raise(RuntimeError("Stack underflow"))
        num = self.buf[self.sp]
        self.sp -= 1
        return num

    def top(self):
        if self.sp < 0:
            raise(RuntimeError("Stack is empty"))
        return self.buf[self.sp]
