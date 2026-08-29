# 1 byte = 8 bits

REGISTERS_NUMBER = 4
REGISTER_SIZE = 1  # 1 byte

registers = [0] * REGISTERS_NUMBER

REGISTERS = {}

for i in range(REGISTERS_NUMBER):
    REGISTERS[0x7230 + i] = registers[i]

CPU_MEMORY = 5760          # bytes
KEYBOARD_MEMORY = 256      # bytes
VIDEO_MEMORY = 2880        # bits
VIDEO_MEMORY_BYTES = 360   # bytes