# experiment 022 — defeating hardcoded offsets

**status:** successful

## objective

determine whether the position of the numerical pattern identifier depends on brush name length.

## results

| brush name | name bytes | decoded size | pattern offset |
|---|---:|---:|---|
| A | 1 | 383 | `0x11F` |
| TWEEK | 5 | 387 | `0x123` |
| TWEEKCRAIG | 10 | 392 | `0x128` |
| TWEEKCRAIGTWEEKCRAIG | 20 | 402 | `0x132` |

all four samples contain the coral identifier `00517C69`.

## derived relationships

```python
name_length = int.from_bytes(data[0xC4:0xC6], "big")

pattern_offset = 0x11E + name_length
expected_size = 382 + name_length
```

the name begins at `0xC6` in the tested layout.

## conclusion

the pattern identifier does not have a universally fixed offset. its position shifts according to the length of the preceding brush name.

## limitations

the derived relationships have been verified for four ASCII names within the tested IPBZ variant.

unicode names and alternative brush layouts require further investigation.

tweek and craig are now officially scientific variables.
