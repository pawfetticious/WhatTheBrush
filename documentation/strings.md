# strings nd metadata

## brush names

in tested ASCII samples, the candidate uint16 BE byte length at `0xC4` precedes name bytes at `0xC6`. experiment 022 supports a dynamic pattern ID offset of `0x11E + L` for the tested layout. do not generalize the total decoded size formula to variable pressure curves or other historical layouts.

CESU-8 nd Java modified UTF-8 remain candidate encodings for supplementary characters. character count, encoded byte count, NUL handling nd truncation rules require controlled verification. preserve raw name bytes when their encoding is uncertain.

research references: experiments 002–004, 015 nd 022.
