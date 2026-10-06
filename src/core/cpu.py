from src.core.instructions import INSTRUCTION_SET

class CPU:
    def __init__(self, debug = False):
        self.PC = 0
        self.HALT = False
        self.debug = debug

    def get_info(self):
        return {
            "PC": self.PC,
            "HALT": self.HALT
        }
    
    def get_instruction(self, line):
        line_0 = line[0]
        opcode = int(f"{line_0:02x}")
        instruction = INSTRUCTION_SET.get(opcode)
        
        if self.debug:
            print("Line:", line.hex(" "))
            print("Opcode:", f"{opcode:02x}")
            print("Instruction:", f"{instruction}" )

        return INSTRUCTION_SET.get(opcode)

"""
def cpu(program, debug = True):
    PC = 0
    HALT = False
    print("\nStarting the CPU:\n")

    while PC < len(program) and HALT == False:
        line = program[PC:PC + 8]
        opcode = line[0]


        opcode = int(f"{opcode:02x}")
        instruction = INSTRUCTION_SET.get(opcode)

        if debug:
            print("Line:", line.hex(" "))
            print("Opcode:", f"{opcode:02x}")
            print("Instruction:", f"{instruction}" )
        if instruction == "NOP":
            PC += 8
            continue

        if instruction == "HALT":
            HALT = True
            print("Turning off the banana cpus")
            break

        if instruction == "MOV":
            destination_size = int(line[1])
            value_size = int(line[2])

            destination = int.from_bytes(
                line[3:3 + destination_size],
                "big"
            )

            value_start = 3 + destination_size
            value = int.from_bytes(line[value_start:value_start + value_size], "big")

            if destination in REGISTERS:
                REGISTERS[destination] = value
            print(REGISTERS)

        if instruction == "JMP":
            continue

        if instruction == "LOAD":
            continue

        if instruction == "STORE":
            continue

        if instruction == "ADD":
            continue

        if instruction == "MUL":
            continue

        if instruction == "DIV":
            continue

        #More Intructions than aren't here!

        if instruction == "VIDEO_WHITE":
            continue
        if instruction == "VIDEO_CLEAR":
            continue
        if instruction == "VIDEO_REFRESH":
            continue

        if PC >= len(program):
            PC = 0
        PC += 8"""