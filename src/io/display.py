from tkinter import Canvas

class CPU_Display:
    def __init__(self, window, memory):
        self.window = window
        memory_data = memory.get_memorys()
        self.VIDEO_WIDTH = memory_data["VIDEO_WIDTH"]
        self.VIDEO_HEIGHT = memory_data["VIDEO_HEIGHT"]
        self.VIDEO_MEMORY = memory_data["VIDEO_MEMORY"]
        self.window.title("Banana CPU")
        self.window.resizable(False, False)
        self.window.configure(bg="#000000")
        self.window.iconbitmap("assets/banana.ico")

        self.scale = 10

        self.window.geometry(
            f"{self.VIDEO_WIDTH * self.scale}x{self.VIDEO_HEIGHT * self.scale}"
        )

        self.canvas = Canvas(
            self.window,
            width=self.VIDEO_WIDTH * self.scale,
            height=self.VIDEO_HEIGHT * self.scale,
            highlightthickness=0,
            bg="black"
        )

        self.canvas.pack()

        self.pixels = []

        for y in range(self.VIDEO_HEIGHT):
            row = []

            for x in range(self.VIDEO_WIDTH):
                pixel = self.canvas.create_rectangle(
                    x * self.scale,
                    y * self.scale,
                    (x + 1) * self.scale,
                    (y + 1) * self.scale,
                    fill="black",
                    outline=""
                )

                row.append(pixel)

            self.pixels.append(row)

    def write(self, address, value):
        self.VIDEO_MEMORY[address] = value & 0xFF

    def refresh(self):
        for y in range(self.VIDEO_HEIGHT):
            for x in range(self.VIDEO_WIDTH):

                address = (y * self.VIDEO_WIDTH + x) * 2

                low = self.VIDEO_MEMORY[address]
                high = self.VIDEO_MEMORY[address + 1]

                color = (high << 8) | low

                # RGB565
                r = ((color >> 11) & 0x1F) * 255 // 31
                g = ((color >> 5) & 0x3F) * 255 // 63
                b = (color & 0x1F) * 255 // 31

                hex_color = f"#{r:02x}{g:02x}{b:02x}"

                self.canvas.itemconfig(
                    self.pixels[y][x],
                    fill=hex_color
                )

    def clear(self):
        for y in range(self.VIDEO_HEIGHT):
            for x in range(self.VIDEO_WIDTH):
                self.canvas.itemconfig(
                    self.pixels[y][x],
                    fill="black"
                )