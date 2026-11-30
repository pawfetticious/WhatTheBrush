# compression

## compression algorithm

IPBZ uses a raw DEFLATE stream beginning at offset `0x08` in the tested QR payloads.

the compressed stream does not require a standard zlib wrapper for decompression.

## decoding

Python's built-in `zlib` module can decompress the binary stream using a negative window size.

```python
import zlib

def decompress_ipbz(payload: bytes) -> bytes:
    if len(payload) <= 8:
        raise ValueError("incomplete IPBZ payload")

    if payload[:4] != b"IPBZ":
        raise ValueError("invalid IPBZ signature")

    return zlib.decompress(payload[8:], wbits=-15)
```

this function expects the original binary QR payload, not the QR image itself.

## encoding

raw DEFLATE recompression can be performed using:

```python
import zlib

def compress_data(data: bytes) -> bytes:
    compressor = zlib.compressobj(wbits=-15)
    return compressor.compress(data) + compressor.flush()
```

however, successful recompression alone does not guarantee that ibisPaint will accept the resulting QR.

header reconstruction nd import validation remain under investigation.

## integrity verification

raw DEFLATE does not include the standard zlib Adler-32 checksum.

whether IPBZ implements its own checksum or integrity verification mechanism remains unknown.

## research references

- [experiment 008](../samples/experiments/008-header-compression/)
- [experiment 009](../samples/experiments/009-binary-structure/)
