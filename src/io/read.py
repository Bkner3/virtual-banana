
def read_binary(file, show_binary=False):
    with open(file, "rb") as f:
        data = f.read()

    HEADER = b"@virtual-banana "

    if not data.startswith(HEADER):
        raise ValueError("Not a Virtual Banana file")

    if show_binary:
        for i in range(0, len(data), 15):
            chunk = data[i:i + 15]
            text = chunk.decode("utf-8", errors="replace")
            print(text)

    return data

