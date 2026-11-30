# strings nd metadata

## brush names

preliminary experiments suggest that brush names are stored as variable-length strings preceded by a byte length field.

## candidate structure

| component | candidate representation |
|---|---|
| string length | uint16 BE |
| string contents | variable-length encoded bytes |

a possible name length field was previously identified at offset `0xC4`, followed by string data at `0xC6`.

these offsets require reverification nd should not be treated as universal across all brush types.

## unicode encoding

preliminary observations suggest that supplementary Unicode characters may be encoded using surrogate-based byte sequences.

candidate encodings include:

- CESU-8
- Java modified UTF-8

additional controlled tests are required to distinguish between these encodings.

## name length limits

earlier experiments investigated the behavior of long ASCII names nd names containing supplementary Unicode characters.

the exact character-counting rules nd maximum encoded byte length remain pending reverification.

## important considerations

character count nd encoded byte length are not necessarily equivalent.

variable-length strings may also shift the offsets of subsequent fields.

## research references

- [experiment 002](../samples/experiments/002-brush-name-encoding/)
- [experiment 003](../samples/experiments/003-unicode-encoding/)
- [experiment 004](../samples/experiments/004-name-length-limit/)
