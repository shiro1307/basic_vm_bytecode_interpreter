# Basic VM Bytecode Interpreter
<img width="640" height="360" alt="folk" src="https://github.com/user-attachments/assets/5395cd09-37ef-4ae9-878d-0a5443da2f64" />


A compact Python stack-based VM, two-pass assembler, and bytecode interpreter.

## Features

- Custom instruction set with arithmetic, stack, and control-flow ops
- Conditional and unconditional jumps
- Two-pass assembler for label resolution

## Quick Start

```bash
python main.py
```

Assembles `program.txt` into bytecode and runs it in the VM.

## Example

```asm
PUSH 10
PUSH 20
ADD
TOP

PRINT "Hello, World!"

HALT
```

```text
30
Hello, World!
```

## Architecture

| File | Role |
|---|---|
| `main.py` | Entry point: assembles and runs the program |
| `assembler.py` | Two-pass assembler; resolves labels to addresses |
| `vm.py` | Executes bytecode instructions sequentially |
| `stack.py` | Execution operand stack |
| `program.txt` | Sample assembly source |
