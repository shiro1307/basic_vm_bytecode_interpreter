import assembler
from vm import VM

with open("program.txt", "r") as file:
    lines = [line.rstrip() for line in file]

program = assembler.assemble(lines)

vm = VM(program)
vm.run()