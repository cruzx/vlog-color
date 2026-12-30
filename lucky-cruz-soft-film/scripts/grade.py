"""Read or update static Final Cut Color Adjustments in plain FCPXML."""
import argparse, csv, math
from pathlib import Path
import xml.etree.ElementTree as ET

UID = 'FxPlug:7E2022A5-202B-4EEB-A311-AC2B585D01B0'
KEYS = '3 17 2 7 1 4 25 16 10 11 12 13 14 15'.split()
FIELDS = 'EV contrast brightness highlights black shadows super_highlights saturation high_w high_t mid_w mid_t shadow_w shadow_t'.split()
HEAD = ['project','layer','offset','duration'] + FIELDS
def collect(root):
    refs = {a.get('id') for a in root.findall('resources/effect') if a.get('uid') == UID}
    result = {}
    for e, project in enumerate(root.iter('project'),1):
        j = 0
        for node in project.iter():
            for fx in node.findall('filter-video'):
                if fx.get('ref') not in refs:
                    continue
                j += 1
                pars = [p for p in fx.findall('param') if p.get('key') in KEYS]
                d = {p.get('key'):p for p in pars}
                key = (str(e),str(j),node.get('offset','0s'),node.get('duration',''))
                if len(pars)!=14 or len(d)!=14 or any(len(p) or p.get('value') is None for p in pars):
                    raise ValueError(f'Unsupported or animated parameters at {key}. No output written.')
                result[key] = [d[k] for k in KEYS]
    if not result:
        raise ValueError('No compatible Color Adjustments found. Add the effect to a project copy and try again.')
    return result
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('input',type=Path)
    ap.add_argument('output',type=Path)
    ap.add_argument('--apply',type=Path,help='CSV with selected rows and absolute values')
    args = ap.parse_args()
    root = ET.parse(args.input,parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True,insert_pis=True))).getroot()
    if root.tag != 'fcpxml':raise ValueError('Expected a plain FCPXML file.')
    layers = collect(root)
    if not args.apply:
        with args.output.open('x',encoding='utf-8',newline='') as f:
            w=csv.writer(f);w.writerow(HEAD)
            for key,ps in layers.items():w.writerow([*key,*[p.get('value') for p in ps]])
        print(len(layers),'layers')
        return
    if args.output.suffix.lower()!='.fcpxml':raise ValueError('The output file must have a .fcpxml extension.')
    affected=set();seen=set()
    with args.apply.open(encoding='utf-8-sig',newline='') as f:
        rd=csv.reader(f)
        if next(rd)!=HEAD:raise ValueError('CSV column names or order do not match.')
        for row in rd:
            key=tuple(row[:4])
            if len(row)!=len(HEAD) or key not in layers or key in seen:raise ValueError(key)
            seen.add(key)
            for i,(p,val) in enumerate(zip(layers[key],row[4:])):
                if not val.strip():continue
                x=float(val)
                if not math.isfinite(x) or abs(x)>(8 if i==0 else 100):raise ValueError((key,val))
                if x!=float(p.get('value')):
                    p.set('value',val);affected.add(key[0])
    if not affected:raise ValueError('No parameter changes detected.')
    for e,p in enumerate(root.iter('project'),1):
        if str(e) in affected:p.set('name',p.get('name','')+' - Soft Film')
    for event in root.iter('event'):
        if any(p.get('name','').endswith(' - Soft Film') for p in event.iter('project')):
            event.set('name',event.get('name','')+' - Soft Film')
    payload=b'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE fcpxml>\n'+ET.tostring(root,encoding='utf-8')
    ET.fromstring(payload)
    with args.output.open('xb') as f:f.write(payload)
    print(len(seen),'rows, projects',sorted(affected))
if __name__=='__main__':main()
