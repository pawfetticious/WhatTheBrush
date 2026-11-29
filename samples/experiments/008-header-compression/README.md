# experiment 008 — header nd compression

35 exported brush QR images were analyzed using pyzbar and Python's zlib module.

## observed header

```text
49 50 42 5A 00 02 23 44
```

| offset | size | description |
|---|---|---|
| 0x00 | 4 bytes | IPBZ signature |
| 0x04 | 4 bytes | unknown constant fields |
| 0x08 | variable | raw DEFLATE stream |

all 35 samples were successfully decompressed using raw DEFLATE starting at offset 0x08.

## decompression

```python
import zlib

assert data[:4] == b"IPBZ"
decompressed = zlib.decompress(data[8:], wbits=-15)
```

## additional observations

- QR payload sizes range from 167 to 220 bytes.
- decompressed sizes range from 384 to 682 bytes.
- the external header remains identical across all tested samples.
- the meaning of bytes 0x04 through 0x07 remains unknown.

## testing environment

- platform: Windows
- ibisPaint version: 1.4.1.6.0

status: compression method and stream offset confirmed for tested samples.
