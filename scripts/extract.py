from pathlib import Path
import json,subprocess,sys
root=Path('upstream/REL_1_9_14/bibdesk')
def read(p):return json.loads(subprocess.check_output(['plutil','-convert','json','-o','-',str(p)]))
def tables(r):
 return {p.stem:read(p) for p in sorted((r/'en.lproj').glob('*.strings'),key=lambda p:({'MainMenu':0,'BibDocument':1,'BDSKEditor':2,'Localizable':4}.get(p.stem,3),p.name))}
if __name__=='__main__':
    Path('build').mkdir(exist_ok=True)
    d=tables(Path(sys.argv[1]) if len(sys.argv)>1 else root)
    v=list(dict.fromkeys(s for t in d.values() for s in sorted(t.values())))
    Path('build/en.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
    Path('build/list').write_text(''.join(str(i)+' '+s.replace('\n','\\n')+'\n' for i,s in enumerate(v,1)))
