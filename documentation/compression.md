# compression

raw DEFLATE starts at offset 8 in tested IPBZ payloads.

```python
import zlib

def decompress_ipbz(payload):
    if len(payload) <= 8 or payload[:4] != b"IPBZ":
        raise ValueError("invalid IPBZ payload")
    return zlib.decompress(payload[8:], -15)

def compress_data(data):
    c = zlib.compressobj(level=9, wbits=-15)
    return c.compress(data) + c.flush()
```

preserve the tested template header. when changing decoded length, update the uint32 BE at 4 to size minus 12 nd the final int32 BE to 4 minus size. H005 synthetic curves were accepted by manual import after length changes. raw DEFLATE has no built-in Adler-32 checksum; other integrity mechanisms remain unresolved. byte-identical recompression is not guaranteed across compressors. historical header conversion remains unvalidated.

references: experiments 008, 009, 012 nd H005.
