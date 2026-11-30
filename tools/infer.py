"""WhatTheBrush — experimental binary inference (Python 3.10+)."""
import argparse
import hashlib
import json
import math
import struct
import zipfile
from pathlib import Path
from collections import Counter, defaultdict


def inputs(path):
    if path.is_dir():
        for p in sorted(path.rglob('*.bin')):
            yield str(p.relative_to(path)), p.read_bytes()
    elif zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            for p in sorted(z.namelist()):
                if p.lower().endswith('.bin'):
                    yield p, z.read(p)
    elif path.suffix.lower() == '.bin':
        yield path.name, path.read_bytes()
    else:
        raise ValueError('Expected a directory, ZIP or BIN file')


def valid(d):
    return len(d) >= 20 and int.from_bytes(d[4:8], 'big') == len(d)-12 and int.from_bytes(d[-4:], 'big', signed=True) == 4-len(d)


def name_candidate(d):
    if len(d) < 382:
        return None
    n = int.from_bytes(d[196:198], 'big')
    if len(d) != 382+n:
        return None
    raw = d[198:198+n]
    try:
        s = raw.decode('utf-8', errors='surrogatepass')
        s = s.encode('utf-16-le', errors='surrogatepass').decode('utf-16-le')
    except UnicodeError:
        return None
    return n, s, raw.hex()


def regions(rows, base):
    if not rows:
        return [], [], []
    length = min(map(len, rows))
    fields, flags, constants = [], [], []
    for i in range(0, length-3, 4):
        c = Counter(d[i:i+4] for d in rows)
        vals = []
        for b, count in sorted(c.items()):
            f = struct.unpack('>f', b)[0]
            vals.append(dict(hex=b.hex(), count=count, uint32=int.from_bytes(b,'big'), int32=int.from_bytes(b,'big',signed=True), float32=f if math.isfinite(f) else None))
        plausible = all(v['float32'] is not None and (v['float32']==0 or 1e-6 <= abs(v['float32']) <= 1e6) for v in vals)
        fields.append(dict(reference=base, offset=i, distinct=len(c), float32_plausible=plausible, values=vals))
    start = None
    for i in range(length+1):
        c = Counter(d[i] for d in rows) if i<length else {}
        if len(c)==1:
            if start is None: start=i
        else:
            if start is not None:
                constants.append(dict(reference=base, offset=start, size=i-start, hex=rows[0][start:i].hex()))
                start=None
            if c:
                mask=0
                for b in c: mask |= b ^ rows[0][i]
                if mask.bit_count() <= 4:
                    flags.append(dict(reference=base, offset=i, varying_mask=f'{mask:02X}', bits=[k for k in range(8) if mask & (1<<k)], values={f'{b:02X}':n for b,n in sorted(c.items())}, status='candidate only; numeric bytes may also vary by bits'))
    return fields, constants, flags


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('-o','--output',type=Path,default=Path('inference'))
    a=p.parse_args()
    unique={}; rejected=[]; total=0
    for path,d in inputs(a.source):
        total+=1
        if not valid(d):
            rejected.append(path); continue
        h=hashlib.sha256(d).hexdigest()
        if h not in unique: unique[h]=[d,[]]
        unique[h][1].append(path)
    if not unique: p.error('No valid binary samples found')
    groups=defaultdict(list); strings=[]
    for h,(d,paths) in unique.items():
        name=name_candidate(d)
        if name is not None:
            n,s,raw=name
            strings.append(dict(sha256=h,paths=paths,length=n,name=s,hex=raw,offset=198))
            groups['name_layout'].append((d,n))
        else:
            groups[f'unclassified_size_{len(d)}'].append((d,None))
    fields=[]; constants=[]; flags=[]; counts={}
    for group,entries in sorted(groups.items()):
        counts[group]=len(entries)
        sections=[('absolute',[d for d,n in entries])]
        if group=='name_layout':
            sections=[('absolute',[d[:196] for d,n in entries]),('name_end',[d[198+n:] for d,n in entries])]
        for ref,rows in sections:
            f,c,b=regions(rows,ref)
            for target,items in [(fields,f),(constants,c),(flags,b)]:
                target.extend(dict(group=group,**item) for item in items)
    a.output.mkdir(parents=True,exist_ok=True)
    for filename,obj in [('fields',fields),('constants',constants),('flags',flags),('strings',strings),('manifest',dict(total=total,unique=len(unique),rejected=rejected,groups=counts,samples=[dict(sha256=h,paths=v[1]) for h,v in unique.items()]))]:
        (a.output/(filename+'.json')).write_text(json.dumps(obj,indent=2,ensure_ascii=True,allow_nan=False)+'\n',encoding='utf-8')
    report=['# IPBZ inference report','',f'- input binaries: {total}',f'- valid binaries: {total-len(rejected)}',f'- unique valid binaries: {len(unique)}',f'- rejected binaries: {len(rejected)}','', '## structural groups','']
    report += [f'- {g}: {n} unique samples' for g,n in counts.items()]
    report += ['',f'- name candidates: {len(strings)}',f'- aligned numeric windows: {len(fields)}',f'- constant regions: {len(constants)}',f'- low-bit variability candidates: {len(flags)}','','## plausible varying float32 windows','','| group | reference | offset | distinct | values |','|---|---|---|---:|---|']
    for f in fields:
        if f['float32_plausible'] and f['distinct']>1:
            values=', '.join(format(v['float32'],'.7g') for v in f['values'])
            report.append(f"| {f['group']} | {f['reference']} | 0x{f['offset']:X} | {f['distinct']} | {values} |")
    report += ['', '## limitations','','All inferred fields are candidates, not semantic identifications. Constant bytes are constant only in this corpus. Single-sample groups provide no variability evidence. Four-byte windows assume alignment relative to their section. Name layout uses the existing 0xC4 length hypothesis and size formula; other layouts are separated by size only. Low-bit variability is not proof of boolean flags.']
    (a.output/'report.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
    print('\n'.join(report[:7])); print(f'Output: {a.output}')

if __name__=='__main__':
    main()
