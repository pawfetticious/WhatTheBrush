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

# what do we know so far!?!?!

it kinda surprises me, since i just started,,, not absolutely nothing.

## general structure and stuff

based on previous research and observations i made throughout of the investigation...

- ibis paint brush codes contain **binary** data identified by the **IPBZ** signature.
- the data contains version info.
- the brush data appears to use **DEFLATE** compression,,
- the brush name (for example helloimrory) appears near the end of the decompressed data:

```
68 65 6C 6C 6F 69 6D 72 6F 72 79
 h  e  l  l  o  i  m  r  o  r  y
```

this is what the brush name looks like when represented in hexadecimal... surprisingly readable compared to the rest of this mess. (ITS A MOCK EXAMPLE OF HOW IT WOULD LOOK WHEN DECOMPRESSED)

these initial observations are partially based on previous research and still need to be independently verified.
### things being investigated:

**research status:**
- 🟢 confirmed — verified nd reproducible.
- 🟡 partial — some findings have been confirmed, but further investigation is needed.
- ⚪ pending — not investigated yet or insufficient evidence.

#### header nd compression

- 🟡 the exact structure nd length of the **IPBZ** header. (8-byte header observed, 2 variants identified; experiments 008–008-B.)
- 🟢 where the compressed data actually begins. (offset `0x08`, raw DEFLATE; experiment 008.)
- 🟡 whether the header stores the compressed or decompressed data size. (no direct size relationship observed in the external header; internal length fields identified in experiment 009.)
- 🟡 whether the compressed data contains a checksum or any kind of integrity verification. (modified payload accepted with unchanged header; additional integrity mechanisms remain unverified.)

#### binary structure

- 🟡 how numerical values r stored (floats? integers? who knows..). (32-bit integers nd IEEE 754 float32 observed; experiments 009–011.)
- 🟢 the byte order (little endian or big endian). (big endian confirmed for tested numerical fields.)
- 🟡 whether numerical values have a fixed or variable length. (multiple fixed-width 32-bit fields identified.)
- 🟡 whether the format uses a fixed structure or a serialization system. (shared binary regions nd length-related fields identified; experiment 009.)
- 🟡 whether some bytes are reserved, padding or constant values. (constant byte sequences observed at `0x00–0x03` nd `0x08–0x0B`; experiment 010.)
- ⚪ whether different brush types contain optional fields.

#### brush parameters

- 🟡 the offsets corresponding to each individual brush parameter.. (absolute thickness at `0x14`, initial thickness at `0x1C` nd initial opacity at `0x24`; experiments 011–012 nd 016–017.)
- 🟡 how percentages, angles, nd other numerical settings r represented. (normalized float32 observed for initial opacity nd initial thickness; absolute float32 pixel values confirmed for brush thickness.)
- 🟡 how toggles such as antialiasing r stored. (preliminary observations; pending reverification.)
- 🟡 whether toggles are stored as individual bytes or packed into bit flags. (candidate bit flags identified; pending reverification.)
- ⚪ whether certain parameters depend on other parameters being enabled.
- ⚪ how pressure sensitivity nd brush dynamics are stored.

#### shapes, patterns nd textures

- ⚪ how brush shapes, patterns nd textures r referenced.
- ⚪ whether custom textures are embedded in the data or referenced through internal IDs.

#### strings nd metadata

- 🟡 how the brush name nd its length r stored. (candidate 16-bit big-endian byte length followed by string data; experiments 002–004, pending reverification.)
- 🟡 how unicode characters in brush names are encoded. (CESU-8 / modified UTF-8 candidate; experiment 003, pending reverification.)
- 🟡 whether the qr data contains unique brush identifiers. (candidate instance ID at `0x0C` nd base brush ID at `0x10`; experiments 006–007 nd 010–011. global uniqueness remains unconfirmed.)

#### compatibility nd version differences

- 🟡 whether the binary structure changes depending on brush type or ibispaint ver. (2 external header variants nd different binary lengths observed; experiments 008–009.)
- ⚪ whether the format contains undocumented or legacy brush parameters.
- ⚪ how ibispaint handles unknown or unsupported parameter values.

#### encoding, decoding nd validation

- 🟡 whether exporting the exact same brush twice produces identical binary data. (identical sample hashes observed; controlled export test pending reverification.)
- 🟢 whether modifying and recompressing the binary data produces a valid, importable brush qr. (confirmed through initial opacity modification in experiment 012 nd absolute brush thickness modification in experiment 017.)
- 🟢 whether importing and re-exporting a brush changes its binary representation. (changes observed in the candidate instance identifier; experiments 006–007.)

oh god what did i get myself into.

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

the meaning of the adjacent field at `0x18` remains unconfirmed.

another tuik has successfully completed its mission.

# tools!!!

aside from documenting the format itself, i also want to develop some tools to make the investigation easier.

- [x] a tool to extract the raw binary data from brush qrs.
- [x] an IPBZ decompressor.
- [x] a binary comparison tool.
- [ ] a parser that converts known brush parameters into readable data (probably JSON).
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
