# IbisPaint Brush Format Research

*... because no one wanted to document it properly.*

hai hello im rory,, im an artist and a developer who suddenly got the great idea of *what if i figure out and document how ibispaint stores and reads brush qrs.*

this originally started bcuz im working on a fork of [procraft](https://github.com/artcraft-android/procraft) named.... [rigcraft](https://github.com/pawfetticious/rigcraft) which allows you to rig (some features are still basic or experimental..) and i wanted to add ibis paint brushes to my fork since ibis paint has some great brushes btw...

but sadly ibis paint is not open source.... so then.. the nightmare began.

# what is this!?!?!?

an independent reverse engineering project focused mainly on the brush format used by ibispaint known as... **IPBZ**!!!

the main goal is to understand and document the format as clearly as possible, so other fellas like me, can implement support for ibispaint qr brushes in their programs... we all say thank you to rory...

# rory how are you doing that /ref

well.. basically im just exporting the same brush multiple times while changing one setting or parameter at a time, then decoding the qrs and comparing their decompressed binary data to figure out which offsets correspond to each parameter... yeah its very tedious.

im documenting each finding alongside its experimental samples so other people can reproduce my results instead of just taking my word for it.

if something isnt fully verified yet, it will be marked as a hypothesis.

im also keeping track of the ibispaint version used for each experiment since the format might change between versions,.,.,.

# what do we know so far!?!?!?

- raw DEFLATE at offset 8, seven header variants in H001, nd three observed historical layouts.
- internal length nd footer relationships; big-endian numerical fields.
- thickness, maximum thickness nd opacity writeback; minimum thickness mapping remains pending writeback.
- pattern identifiers nd candidate resource references (020–024).
- 389 candidate native preset records from static analysis, not a complete brush catalog importer.
- variable-length pressure curves with successful synthetic QR import (H005).

WE MADE THE MALDITAS CURVITAS OUTSIDE IBISPAINT.

exact header semantics, Unicode encoding, texture serialization nd pressure interpolation remain unresolved. see [FORMAT.md](FORMAT.md) nd [RESEARCH_STATE.md](RESEARCH_STATE.md) for evidence nd limitations.

# where is the actual documentation

this readme is mostly an introduction and a general overview of the investigation,,, im planning to keep the actual technical stuff in separate files so this doesnt turn into an unnecessarily long wall of text.

this is approximately how i want to organize everything:

```
.
├── README.md
├── LICENSE
├── FORMAT.md
├── documentation/
│   ├── header.md
│   ├── compression.md
│   ├── parameters.md
│   ├── textures.md
│   ├── strings.md
│   └── unknown_fields.md
├── samples/
│   ├── qr/
│   ├── decoded/
│   └── experiments/
├── tools/
│   ├── decode.py
│   ├── compare.py
│   ├── encode.py
│   └── infer.py
└── tests/
```

this structure is subject to change throughout the investigation btw... some of these files might not exist yet.

## how findings will be documented

each identified field should ideally have:

- its offset within the decompressed data.
- its size in bytes.
- its data type.
- its byte order (if applicable).
- its possible values.
- the brush parameter it corresponds to.
- the ibispaint version it was tested on.
- experimental samples supporting the finding.
- its verification status.

### verification status

| status | meaning |
|---|---|
| confirmed | verified through reproducible experiments. |
| hypothesis | there is evidence suggesting this might be correct but it still needs further testing. |
| unknown | i have absolutely no idea what this is. |

please keep in mind that an offset confirmed in one version of ibispaint might not necessarily be valid in another version.

# experimental samples

im planning to include the original qr codes, their extracted binary data, their decompressed contents and information about what settings were changed during each experiment.

each experiment should contain enough information for someone else to reproduce it.

for example:

```
experiment: brush_spacing_001
ibispaint version: TBD
brush type: TBD
modified parameter: spacing
original value: 10%
modified value: 50%
verification status: pending
```

(this is an illustrative example of how experiments will be organized, not an actual experiment.)

the idea is to avoid having a bunch of random binary files with absolutely no explanation as to what they contain.

## experiment 015 — predictive binary mapping

instead of manually staring at hexadecimal data until my brain stops working,,, i made `tools/infer.py` to automatically look for possible structures across our decoded samples.

it validates the samples, removes duplicates using SHA-256 hashes, and searches for candidate numerical fields, constant regions, bit flags nd length-prefixed strings.

- [experiment 015 results](samples/experiments/015-predictive-binary-mapping/) — exploratory.
- [inference tool](tools/infer.py)

these candidates are NOT confirmed brush parameters. controlled experiments are still needed to figure out what they actually mean.

## experiment 017 — absolute brush thickness mapping

WE GOT ANOTHER FLOAT!!!

the absolute brush thickness is stored as a big-endian float32 at offset `0x14` within the tested decompressed binary structure.

to validate this finding, i modified a 20 px brush directly in its binary representation, changed its thickness to 17.5 px, reconstructed the IPBZ payload nd generated a new qr.

ibispaint successfully imported the modified brush, displayed the expected thickness nd allowed drawing normally (manual import test).

- [experiment 017 results](samples/experiments/017-absolute-brush-thickness-mapping/) — confirmed through manual reimport.

experiment 018 subsequently mapped `0x18` to maximum thickness, with a reported 200 px import.

another tuik has successfully completed its mission.

# tools!!!

aside from documenting the format itself, i also want to develop some tools to make the investigation easier.

- [x] a tool to extract the raw binary data from brush qrs.
- [x] an IPBZ decompressor.
- [x] a binary comparison tool.
- [x] a partial parser for known brush parameters (not a complete format parser).
- [x] a brush encoder that reconstructs valid IPBZ data.
- [x] a tool that generates importable brush qrs.
- [x] an automated binary inference tool (`tools/infer.py`; experimental).
- [ ] eventually... an actual ibispaint brush importer for rigcraft.

the tools are written in python for now since its convenient for experimenting with binary data.

| tool | what it does |
|---|---|
| [`decode.py`](tools/decode.py) | extracts nd decompresses brush qr data |
| [`compare.py`](tools/compare.py) | compares decoded binary samples |
| [`encode.py`](tools/encode.py) | reconstructs IPBZ data nd generates brush qrs using an existing template |
| [`infer.py`](tools/infer.py) | automated binary structure inference |

# other fellas who attempted this

im not the first person to look into this format!!

here are some previous projects that helped me find a starting point:

- [HatLink/reeng-ibispaint](https://github.com/HatLink/reeng-ibispaint) — previous research into ibispaint file formats, including IPBZ.
- [VarunVF/brush_converter](https://github.com/VarunVF/brush_converter) — a brush conversion project that also identifies the IPBZ format.

please check out their work too,,,

# can i contribute?

YES PLEASE.

if you happen to know something about IPBZ that isnt documented here, or you found something wrong with my research, feel free to open an issue or a pull request.

things that would be particularly helpful:

- experimental samples with known brush settings.
- findings from different ibispaint versions.
- corrections to existing documentation.
- identification of unknown fields.
- improvements to the decoding nd encoding tools.
- information about how different brush types are structured.

if you're submitting a finding please try to include enough evidence for other people to reproduce it.

we are NOT spreading hexadecimal misinformation here.

# is this finished?

no.

this is an ongoing research project and a lot of the format is still unknown. the documentation will change as more discoveries are made, and some earlier hypotheses might end up being completely wrong.

also, understanding the brush format doesnt automatically mean that another drawing program will be able to recreate every ibispaint brush perfectly. different programs have different brush engines and some parameters might not have an equivalent.

the goal is to understand the format first and figure out compatibility afterwards.

# disclaimer

this is an independent and unofficial reverse engineering project. it is not affiliated with, endorsed by or sponsored by ibis inc.

the purpose of this research is interoperability, education and documentation of the brush format.

ibispaint and its associated assets belong to their respective owners. this project does not claim ownership over the original software or its proprietary resources.

# license

the original code and documentation in this repository are available under the [MIT License](LICENSE), unless otherwise specified.

third-party resources remain subject to their respective licenses.

---

made by rory.

all of this because i wanted some cool brushes in my drawing program
## latest milestone — H005

synthetic pressure curves successfully imported. next: historical layout migration. pip gets another biscuit.
