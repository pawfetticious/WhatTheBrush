# local lab / independence update

Windows CMD, from repository root:

```cmd
py -m pip install --user -r requirements.txt
py -X utf8 tools/experiment.py samples/experiments/018-maximum-thickness/samples -o output018
py -X utf8 tools/patch.py samples/experiments/018-maximum-thickness/samples/MAX30.png maximum_thickness 200 -o modified200.png
py -X utf8 tools/parse.py modified200.png
py -X utf8 tools/package.py samples/experiments/018-maximum-thickness/samples -o packaged018
```

Other commands: batch.py FOLDER -o OUTPUT; report.py FOLDER -o OUTPUT; patch.py QR 0x18 200 -o OUTPUT.png. Use a fresh output directory each time, outside the input directory. Paste results.json into chat for interpretation. Compare only same-layout samples; differing lengths make positional comparisons unreliable. Candidate windows are aligned interpretations, not proof of field semantics. Patch only your own brush samples and retain originals. Manual import is always required. ZBar native library may be required on non-Windows platforms. The parser only exposes four currently mapped fields, not a full specification.
