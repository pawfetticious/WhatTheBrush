## experiment 004-B — multibyte name length

50 palette emojis (🎨) were used as the brush name to exceed 255 encoded bytes without exceeding 50 characters.

AND IT WORKED.

### results

- character count: 50
- encoded name length: 300 bytes
- length field offset: 0xC4
- length field value: 01 2C
- name offset: 0xC6
- QR payload size: 220 bytes
- decompressed size: 682 bytes

each emoji is represented by the following six-byte sequence:

```
ED A0 BC ED BE A8
```

the sequence occurs exactly 50 times in the decompressed data.

### conclusion

the brush name length is stored as a big-endian byte count using a two-byte field in the observed structure.

the name begins at offset 0xC6 and its length is not limited to 255 encoded bytes.

the results also support a 50-character name limit rather than a 50-byte limit.

the exact encoding remains consistent with CESU-8 or Java Modified UTF-8.

status: confirmed for the tested samples.
