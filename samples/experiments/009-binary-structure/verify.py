from pathlib import Path

files = list(Path("decoded").glob("*.bin"))
assert files, "No binary samples found"

for file in files:
    data = file.read_bytes()
    size = len(data)

    internal = int.from_bytes(data[4:8], "big")
    footer = int.from_bytes(
        data[-4:], "big", signed=True
    )

    assert internal == size - 12, file.name
    assert footer == 4 - size, file.name

    print(f"PASS: {file.name}")

print(f"{len(files)}/{len(files)} samples passed")
