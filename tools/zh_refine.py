"""Restore ordinary words that resemble variables in the italic print of theorems."""
import json
from pathlib import Path
import re


def refinement_records(plans, records, skip_pages=()):
    units={u['id']:u for page in plans.values() for u in page if 'id' in u}
    safe={'of','OF','at','if','If','by','to','To','or','on','be','in','is','the','THE'}
    revised=[]
    mapping={}
    for record in records:
        key=record['id']
        if int(key[1:5]) in skip_pages:
            continue
        text=record['text']
        tokens=dict(units[key]['tokens'])
        hints=dict(record['hints'])
        for token,value in record['hints'].items():
            if value in safe:
                text=text.replace(token,value)
                tokens.pop(token)
                hints.pop(token)
                continue
            axis=re.fullmatch(r'([xyz])-(axis|values|interval)([.,;)]?)',value)
            plane=re.fullmatch(r'([xyab]),([xyab])-plane([.,;)]?)',value)
            if axis:
                variable,suffix,tail=axis.groups()
                text=text.replace(token,token+'-'+suffix+tail)
                tokens[token]=f'<i>{variable}</i>'
                hints[token]=variable
            if plane:
                a,b,tail=plane.groups()
                text=text.replace(token,token+'-plane'+tail)
                tokens[token]=f'<i>{a},{b}</i>'
                hints[token]=f'{a},{b}'
        if text!=record['text']:
            mapping[key]=tokens
            revised.append({'id':key,'text':text,'hints':hints})
    return revised,mapping


def prepare_refinements(outdir):
    plans=json.loads((outdir/'plan.json').read_text())
    records=json.loads((outdir/'source.json').read_text())
    skip=set()
    for file in Path(__file__).parent.glob('zh_*pages.json'):
        skip.update(map(int,json.loads(file.read_text())))
    targets,mapping=refinement_records(plans,records,skip)
    (outdir/'refine-source.json').write_text(json.dumps(targets,ensure_ascii=False))
    (outdir/'refine-plan.json').write_text(json.dumps(mapping,ensure_ascii=False))
    print(f'Prepared {len(targets)} typography refinements.')


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('outdir',type=Path)
    prepare_refinements(p.parse_args().outdir)
