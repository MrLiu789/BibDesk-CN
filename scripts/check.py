from compare import compare,Path,load,tables
from extract import root,read
from localize import validate
import re
t=load('zh-Hans')
old=tables(root)
assert not compare(old,old,t)
a={'X':{'1':'a','2':'b','3':'%ld'}}
b={'X':{'1':'c','3':'%ld','4':'d'}}
assert [i['flags'] for i in compare(a,b,{'%ld':'%@'})]==[['changed','missing'],['removed'],['format'],['added','missing']]
for v in ['%ld %@','%@','%d %ld','%@ %ld\n']:
    try:validate('%@ %ld',v)
    except ValueError:continue
    raise AssertionError(v)
for src in (Path('work/bibdesk'),Path('build/BibDesk-CN-Preview.app/Contents/Resources')):
    assert tables(src)==old
    z=src/'zh-Hans.lproj'
    assert {p.stem for p in z.glob('*.strings')}==old.keys()
    for name,tab in old.items():
        want={k:t[v] for k,v in tab.items()}
        if name=='Localizable':want.update({k:t[v] for k,v in load('aliases').items()})
        assert read(z/(name+'.strings'))==want,name
    for web in load('web'):
        assert (z/web).read_bytes()==(Path('work/bibdesk/zh-Hans.lproj')/web).read_bytes()
proj=read(Path('work/bibdesk/Bibdesk.xcodeproj/project.pbxproj'))
objs=proj['objects']
assert 'zh-Hans' in objs[proj['rootObject']]['knownRegions']
paths=[]
for group in objs.values():
    if group['isa']!='PBXVariantGroup':continue
    children=[objs[x] for x in group['children']]
    zh=[x['path'] for x in children if x.get('name')=='zh-Hans']
    if not zh:continue
    en,=[x['path'] for x in children if x.get('name')=='en']
    assert zh==[en.replace('en.lproj/','zh-Hans.lproj/')]
    paths.extend(zh)
assert len(set(paths))==len(paths)==64
print('PASS: translation checks, comparison fixtures, bundle and 64 project references')
