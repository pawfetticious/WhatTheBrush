"""Local research toolkit; offsets refer to decompressed bytes."""
import argparse, hashlib, json, math, struct, shutil, zipfile
from pathlib import Path
from decode import extract_qr, decompress_ipbz
FIELDS={'thickness':0x14,'maximum_thickness':0x18,'initial_thickness':0x1c,'initial_opacity':0x24}
def load(p):
    p=Path(p)
    if p.suffix.lower()=='.bin': return None,p.read_bytes()
    raw=p.read_bytes() if p.suffix.lower()=='.ipbz' else extract_qr(p)
    return raw,decompress_ipbz(raw)
def validate(d):
    if len(d)<44 or int.from_bytes(d[4:8],'big')!=len(d)-12 or int.from_bytes(d[-4:],'big',signed=True)!=4-len(d): raise ValueError('Unexpected internal structure')
def fields(d):
    validate(d)
    return {k:struct.unpack_from('>f',d,o)[0] for k,o in FIELDS.items()}
def samples(folder):
    return sorted(p for p in Path(folder).iterdir() if p.is_file() and p.suffix.lower() in ('.png','.jpg','.jpeg','.ipbz','.bin'))
def batch(folder,out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True); rows=[]; blobs=[]
    for p in samples(folder):
        raw,d=load(p); validate(d); stem=p.name
        (out/(stem+'.bin')).write_bytes(d)
        if raw: (out/(stem+'.ipbz')).write_bytes(raw)
        rows.append(dict(sample=p.name,size=len(d),sha256=hashlib.sha256(d).hexdigest(),header=raw[:8].hex() if raw else None,fields=fields(d))); blobs.append(d)
    if not rows: raise ValueError('No samples found')
    return rows,blobs
def experiment(folder,out):
    rows,ds=batch(folder,Path(out)/'decoded'); n=min(map(len,ds)); changes=[i for i in range(n) if len({d[i] for d in ds})>1]; windows=[]
    for o in sorted({i//4*4 for i in changes}):
        if o+4<=n:
            windows.append(dict(offset=hex(o),hex=[d[o:o+4].hex() for d in ds],float32=[struct.unpack_from('>f',d,o)[0] for d in ds],uint32=[int.from_bytes(d[o:o+4],'big') for d in ds]))
    report=dict(samples=rows,changed_offsets=[hex(i) for i in changes],equal_lengths=len(set(map(len,ds)))==1,candidate_windows=windows)
    # JSON does not support NaN or infinity.
    for w in windows: w['float32']=[v if math.isfinite(v) else str(v) for v in w['float32']]
    text=json.dumps(report,indent=2); (Path(out)/'results.json').write_text(text,encoding='utf8'); print(text); return report
def patch(source,field,value,out):
    from encode import encode_ipbz,generate_qr
    raw,d=load(source); validate(d)
    if raw is None: raise ValueError('Use QR or IPBZ template, not bare BIN')
    o=FIELDS[field] if field in FIELDS else int(field,0)
    if o<0x14 or o+4>len(d)-4 or not math.isfinite(value): raise ValueError('Invalid field or value')
    b=bytearray(d); struct.pack_into('>f',b,o,value); payload=encode_ipbz(b,raw[:8]); out=Path(out); out.parent.mkdir(parents=True,exist_ok=True); generate_qr(payload,out); out.with_suffix('.ipbz').write_bytes(payload); out.with_suffix('.bin').write_bytes(b)
    assert decompress_ipbz(payload)==b
    print('Roundtrip PASS; manual ibisPaint import pending:',out)
def main():
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='cmd',required=True)
    for name in ('batch','experiment','report','package'):
        a=s.add_parser(name); a.add_argument('folder'); a.add_argument('-o',default='lab-output')
    a=s.add_parser('parse'); a.add_argument('source')
    a=s.add_parser('patch'); a.add_argument('source'); a.add_argument('field'); a.add_argument('value',type=float); a.add_argument('-o',default='modified.png')
    a=p.parse_args()
    if a.cmd=='parse': print(json.dumps(fields(load(a.source)[1]),indent=2))
    elif a.cmd=='patch': patch(a.source,a.field,a.value,a.o)
    elif a.cmd=='batch': print(json.dumps(batch(a.folder,a.o)[0],indent=2))
    else:
        r=experiment(a.folder,a.o)
        if a.cmd in ('report','package'):
            lines=['# experiment report','','Automated observations; parameter meanings and import behavior require manual validation.','','| sample | bytes | SHA-256 |','|---|---:|---|']+[f"| {x['sample']} | {x['size']} | {x['sha256']} |" for x in r['samples']]+['','Changed offsets: '+', '.join(r['changed_offsets']),'','Manual import: pending.']
            (Path(a.o)/'README.md').write_text('\n'.join(lines),encoding='utf8')
        if a.cmd=='package':
            dest=Path(a.o)/'samples'; dest.mkdir(exist_ok=True)
            for f in samples(a.folder): shutil.copy2(f,dest/f.name)
            print(shutil.make_archive(str(Path(a.o).resolve()),'zip',a.o))
if __name__=='__main__': main()
