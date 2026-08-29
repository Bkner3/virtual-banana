from src.core.instructions import INSTRUCTION_SET
from src.memory.memory import REGISTERS, CPU_MEMORY, KEYBOARD_MEMORY, VIDEO_MEMORY, VIDEO_MEMORY_BYTES

def cpu(program):
    PC = 0
    print("\nStarting the CPU:\n")

    while PC < len(program):
        line = program[PC:PC + 16]

        print("Line:", line.hex(" "))

        opcode = line[0]

        print("Opcode:", f"{opcode:02x}")

        instruction = INSTRUCTION_SET.get(f"{opcode:02x}")

        if instruction == "NOP":
            PC += 16
            continue

        if instruction == "HALT":
            print("Turning off the banana cpus")
            break

        PC += 16