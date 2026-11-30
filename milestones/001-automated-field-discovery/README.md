## milestone — automated field discovery!!!

WE HAVE AUTOMATED THE EXPERIMENTS.

during experiment 019, the local research toolkit successfully identified a previously unmapped brush parameter through automated binary comparison.

without having the minimum thickness offset registered in the known field parser, the analyzer:

- decoded all 4 IPBZ qr samples
- verified consistent binary lengths of 390 bytes
- isolated changes at offsets `0x98` nd `0x99`
- identified a candidate big-endian float32 at `0x98`
- recovered the exact experimental values: 1.0, 5.0, 10.0 nd 15.0
- generated a structured JSON report containing the findings

388 out of 390 bytes remained unchanged.

this marks the first demonstrated discovery of an unmapped parameter using the local automated research workflow.

the toolkit can now assist with discovering unknown fields instead of exclusively reading previously documented ones.

semantic identification still requires controlled experiments, nd write-back validation remains necessary.

the entire workflow was successfully executed locally on windows.









<img width="200" height="200" alt="200w" src="https://github.com/user-attachments/assets/52c9217d-cc36-45e5-9118-590dc34cbd67" />
