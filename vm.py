from stack import Stack

class VM:
    def __init__(self, program, stacksize=256):
        self.program = program
        self.pc = 0
        self.stack = Stack(stacksize)
        self.halted = False

    def run(self):
        while not self.halted:
            opcode = self.fetch_token()

            if opcode == "HALT":
                self.halted = True
                continue

            self.execute_instruction(opcode)

    def fetch_token(self):
        if self.pc < 0 or self.pc >= len(self.program):
            raise(RuntimeError(f"Invalid instruction address: {self.pc}"))

        opcode = self.program[self.pc]
        self.pc += 1

        #fetch_token and move on

        return opcode

    def execute_instruction(self, opcode):

        if opcode == "PUSH":
            number = self.fetch_token()
            self.stack.push(number)
        elif opcode == "POP":
            self.stack.pop()
        elif opcode == "TOP":
            print(self.stack.top())
        elif opcode == "DUP":
            self.stack.push(self.stack.top())
        elif opcode == "SWAP":
            a = self.stack.pop()
            b = self.stack.pop()
            self.stack.push(a)
            self.stack.push(b)
        elif opcode == "ADD":
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.push(a+b)
        elif opcode == "SUB":
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.push(a-b)
        elif opcode == "MUL":
            b = self.stack.pop()
            a = self.stack.pop()
            self.stack.push(a * b)
        elif opcode == "PRINT":
            str_literal = self.fetch_token()
            print(str_literal)
        elif opcode == "READ":
            num = int(input())
            self.stack.push(num)
        elif opcode == "JMPEQ0":
            target = self.fetch_token()
            if self.stack.top() == 0:
                self.pc = target
        elif opcode == "JMPGT0":
            target = self.fetch_token()
            if self.stack.top() > 0:
                self.pc = target
        elif opcode == "JMPLT0":
            target = self.fetch_token()
            if self.stack.top() < 0:
                self.pc = target
        elif opcode == "JMP":
            self.pc = self.fetch_token()
        else:
            raise(RuntimeError(f"Unknown opcode: {opcode}"))