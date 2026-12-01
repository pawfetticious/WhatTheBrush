# local lab / independence update

Windows CMD, from repository root:

```cmd
py -m pip install --user -r requirements.txt
py -X utf8 tools/experiment.py samples/experiments/018-maximum-thickness/samples -o output018
py -X utf8 tools/patch.py samples/experiments/018-maximum-thickness/samples/MAX30.png maximum_thickness 200 -o modified200.png
py -X utf8 tools/parse.py modified200.png
py -X utf8 tools/package.py samples/experiments/018-maximum-thickness/samples -o packaged018
```

other recorded commands: `batch.py FOLDER -o OUTPUT`, `report.py FOLDER -o OUTPUT`, `patch.py QR 0x18 200 -o OUTPUT.png` (invoke with `py -X utf8 tools/`). use fresh output directories outside input directories. ZBar native library may be required on non-Windows platforms.

## variable layouts

record original header, decoded length, sample hash, settings nd import result. compare fixed offsets only within matching layouts. align variable strings nd curve arrays structurally. validate counts against remaining bytes before reading. preserve unknown fields, update both length fields when resizing, nd manually import generated QR codes.

existing parser exposes four mapped fields according to the previous lab notes. tool source has not been reviewed in this update; dynamic curve support is not assumed. retain originals nd use your own or authorized samples. candidate windows are not proof of semantics.

pip recommends keeping backups. for once, pip is right.
