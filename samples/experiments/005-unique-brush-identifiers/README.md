# experiment 005 — unique brush identifiers

a brush named hb was duplicated inside ibispaint while preserving its name and all of its parameters.

both brushes were then exported as qr codes.

## results

- both PNG files are exactly 23165 bytes.
- both images have identical pixel data.
- both files have the same SHA-256 hash:

```
a1fd6c20435dbb8b66fa8e9e7f895329d2ef89d2a0a8077cc5a69031722bd11e
```

## conclusion

duplicating the tested brush did not introduce any observable unique identifier into its exported QR data.

this does not rule out the existence of internal brush identifiers within ibispaint itself, but no instance-specific differences were observed in these exports.

status: confirmed for the tested samples.

ibispaint version: TBD.
