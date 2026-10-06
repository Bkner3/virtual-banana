from tkinter import Tk
from src.io.read import read_binary

from src.core.cpu import CPU, INSTRUCTION_SET
from src.io.display import CPU_Display
from src.memory.memory import MEMORY

window = Tk()

def tick():
    window.update_idletasks()
    window.update()

def init():
    memory = MEMORY()
    display = CPU_Display(window, memory)
    cpu = CPU()
    return memory, display, cpu

def main(file):
    memory, display, cpu = init()
    cpu_info = cpu.get_info()

    HALT = cpu_info["HALT"]
    PC = cpu_info["PC"]

    program = read_binary(file)
    debug = True

    print("\nStarting the CPU:\n")

    while PC < len(program) and HALT == False:
        line = program[PC:PC + 8]
        instruction = cpu.get_instruction(line)

        if instruction == "NOP":
            PC += 8
            continue

        if instruction == "HALT":
            HALT = True
            print("Turning off the banana cpus")
            break


