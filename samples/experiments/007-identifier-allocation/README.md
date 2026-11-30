# experiment 007 — identifier allocation

a different brush based on an ibispaint default brush was used to investigate whether the incremental field is shared across different brushes.

## results

| sample | offset 0x0C–0x0F | decimal value |
|---|---|---:|
| hb original | 00 00 27 13 | 10003 |
| hb duplicate | 00 00 27 13 | 10003 |
| hb import 1 | 00 00 27 14 | 10004 |
| hb import 2 | 00 00 27 15 | 10005 |
| hb import 3 | 00 00 27 16 | 10006 |
| 我是天才 | 00 00 27 17 | 10007 |
| TEST 007 original | 00 00 27 18 | 10008 |
| TEST 007 reimported | 00 00 27 19 | 10009 |

both TEST 007 samples contain 167 bytes of QR payload and 390 bytes of decompressed data.

only one byte differs between them:

```
offset:   0x0F
original: 18
imported: 19
```

## conclusion

the incremental field appears to be shared across different brushes rather than being specific to a single brush.

duplicating a brush preserves its existing value, while importing a brush appears to assign a new one.

this strongly supports the hypothesis that the field represents an incremental brush identifier.

## verification status

- incremental behavior: confirmed for tested samples.
- shared allocation across different brushes: supported by experimental evidence.
- exact purpose of the field: hypothesis.

ibispaint version: TBD.

## experiment 007-B — persistence across sessions

ibispaint was restarted before importing and re-exporting TEST 007 again.

### results

| sample | offset 0x0C–0x0F | decimal value |
|---|---|---:|
| original | 00 00 27 18 | 10008 |
| first import | 00 00 27 19 | 10009 |
| import after restart | 00 00 27 1A | 10010 |

all three samples contain 167 bytes of QR payload and 390 bytes of decompressed data.

only the byte at offset 0x0F changes between consecutive samples.

### conclusion

the incremental allocation appears to persist across application sessions.

this provides further evidence for the brush identifier hypothesis, although the exact purpose of the field remains unconfirmed.

## testing environment

- platform: Windows
- ibisPaint version: 1.4.1.6.0
- brush format: IPBZ
