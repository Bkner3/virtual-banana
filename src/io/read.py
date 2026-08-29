def read_binary(file, show_hex=False):
    with open(file, "rb") as f:
        data = f.read()

    HEADER = b"@virtual-banana "

    if not data.startswith(HEADER):
        raise ValueError("Not a Virtual Banana file")

    # Remove o header
    data = data[len(HEADER):]

    if show_hex:
        for i in range(0, len(data), 16):
            chunk = data[i:i + 16]
            print(chunk.hex(" "))

    return data