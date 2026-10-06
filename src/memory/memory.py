class MEMORY:
    def __init__(self):
        self.REGISTERS_NUMBER = 4
        self.REGISTER_SIZE = 1  # bytes

        self.registers = [0] * self.REGISTERS_NUMBER

        self.REGISTERS = {}

        for i in range(self.REGISTERS_NUMBER):
            self.REGISTERS[0x7230 + i] = self.registers[i]

        self.CPU_MEMORY = 5760      # bytes
        self.KEYBOARD_MEMORY = 256  # bytes

        self.CPU_MEMORY_DATA = [0] * self.CPU_MEMORY
        self.KEYBOARD_MEMORY_DATA = [0] * self.KEYBOARD_MEMORY

        self.VIDEO_WIDTH = 60
        self.VIDEO_HEIGHT = 48

        self.VIDEO_MEMORY_BYTES = (
            self.VIDEO_WIDTH *
            self.VIDEO_HEIGHT *
            2
        )

        self.VIDEO_MEMORY = [0] * self.VIDEO_MEMORY_BYTES

    def WriteRegister(self, register_address, value):
        if register_address in self.REGISTERS:
            self.REGISTERS[register_address] = value & 0xFF
        else:
            raise ValueError("Invalid register address")

    def WriteMemory(self, address, value):
        if 0 <= address < self.CPU_MEMORY:
            self.CPU_MEMORY_DATA[address] = value & 0xFF

        elif self.CPU_MEMORY <= address < self.CPU_MEMORY + self.KEYBOARD_MEMORY:
            keyboard_address = address - self.CPU_MEMORY
            self.KEYBOARD_MEMORY_DATA[keyboard_address] = value & 0xFF

        else:
            raise ValueError("Invalid memory address")

    def ReadRegister(self, register_address):
        if register_address in self.REGISTERS:
            return self.REGISTERS[register_address]
        else:
            raise ValueError("Invalid register address")

    def ReadMemory(self, address):
        if 0 <= address < self.CPU_MEMORY:
            return self.CPU_MEMORY_DATA[address]

        elif self.CPU_MEMORY <= address < self.CPU_MEMORY + self.KEYBOARD_MEMORY:
            keyboard_address = address - self.CPU_MEMORY
            return self.KEYBOARD_MEMORY_DATA[keyboard_address]

        else:
            raise ValueError("Invalid memory address")

    def get_memorys(self):
        return {
            "REGISTERS": self.REGISTERS,
            "CPU_MEMORY_DATA": self.CPU_MEMORY_DATA,
            "KEYBOARD_MEMORY_DATA": self.KEYBOARD_MEMORY_DATA,
            "VIDEO_MEMORY": self.VIDEO_MEMORY,
            "VIDEO_WIDTH": self.VIDEO_WIDTH,
            "VIDEO_HEIGHT": self.VIDEO_HEIGHT
        }
