# experiment 023 — mysterious sixteen-byte things

**status:** resource correlation identified

## objective

investigate the two candidate resource references present in the tested IPBZ layout.

## observed structure

| offset | size | description |
|---|---:|---|
| `0x9C` | 4 | value 16 |
| `0xA0` | 16 | first reference |
| `0xB0` | 4 | value 16 |
| `0xB4` | 16 | second reference |

both reference blocks are preceded by `00000010`, consistent with a big-endian length prefix.

## first reference

| pattern | reference |
|---|---|
| coral | `2F69BBF051A42BDA7F788A971471BD3E` |
| block | `AE18B70DE01611C366EE41A3C910E980` |
| brushstroke | `8347650697E980CA9D185743D9065C8B` |
| grunge texture | `9056F4A36FCF714748F3725EDBA76945` |

## second reference

all four samples contain the same second reference:

`A54F0041A9E15B050F25C463F1DB7449`

## conclusion

the first reference varies with the selected brush pattern, while the second remains constant across the tested samples.

the exact encoding and origin of these references remain unknown.

their length alone does not establish that they are MD5 hashes.

functional investigation continues in tuik 024.

pip has discovered mysterious hexadecimal spaghetti.
