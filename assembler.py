
NO_OPERAND = {
    "POP", "TOP", "DUP", "SWAP",
    "ADD", "SUB", "MUL", "READ", "HALT"
}

JUMP_INSTRUCTIONS = {
    "JMPEQ0", "JMPGT0", "JMPLT0", "JMP"
}


def assemble(lines):
    program = []
    labels = {}
    unresolved_jumps = []

    # PASS 1: Parse instructions and record labels
    for line in lines:
        parts = line.split()

        if not parts:
            continue

        opcode = parts[0]

        # Label definition
        if opcode.endswith(":"):
            label = opcode[:-1]

            if label in labels:
                raise RuntimeError(f"Duplicate label: {label}")

            labels[label] = len(program)
            continue

        # Instruction
        program.append(opcode)

        if opcode == "PUSH":
            program.append(int(parts[1]))

        elif opcode == "PRINT":
            string = " ".join(parts[1:])[1:-1]
            program.append(string)

        elif opcode in JUMP_INSTRUCTIONS:
            unresolved_jumps.append(len(program))
            program.append(parts[1])

        elif opcode not in NO_OPERAND:
            raise RuntimeError(f"Unknown opcode: {opcode}")

    # PASS 2: Resolve jump labels
    for position in unresolved_jumps:
        label = program[position]

        if label not in labels:
            raise RuntimeError(f"Undefined label: {label}")

        program[position] = labels[label]

    return program
