def read_binary(file, show_hex=False):
    with open(file, "rb") as f:
        data = f.read()

    HEADER = b"@banana "

    if not data.startswith(HEADER):
        raise ValueError("Not a Virtual Banana file")

    data = data[len(HEADER):]

    if show_hex:
        for i in range(0, len(data), 8):
            chunk = data[i:i + 8]
            print(chunk.hex(" "))

    return data