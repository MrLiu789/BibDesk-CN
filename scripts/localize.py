"""Generate an isolated localized tree from a pristine BibDesk source directory."""
from extract import Path,root,read,tables,json,sys,subprocess
import shutil,hashlib,re,difflib
def load(name):
    return json.loads(Path('locale',name+'.json').read_text())
def tokens(s):
    return re.findall(r'%%|%(?:\d+\$)?[-+0-9.]*[lhzqt]*[@diuoxXfFeEgGcCsSpUn]|%|\\[a-z]+|\n',s)
def validate(s,v):
    if not v or tokens(s)!=tokens(v) or (s[0].isspace(),s[-1].isspace())!=(v[0].isspace(),v[-1].isspace()):
        raise ValueError((s,v,tokens(s),tokens(v)))
def patched(src,files):
    if 'zh-Hans' in src:raise ValueError('Review upstream Chinese localization first')
    lines=[]
    for line in src.splitlines(True):
        lines.append(line)
        if line.strip()=='knownRegions = (':
            lines.append('\t\t\t\t"zh-Hans",\n')
        m=re.search(r'(\w{24}) /\* en \*/ = .*path = en.lproj/([^;]+);',line)
        if not m or m[2] not in files:continue
        uid=hashlib.sha256(('zh-Hans/'+m[2]).encode()).hexdigest()[:24].upper()
        assert uid not in src
        lines.append(line.replace(m[1],uid).replace('/* en */','/* zh-Hans */').replace('name = en;', 'name = "zh-Hans";').replace('path = en.lproj/'+m[2]+';', 'path = "zh-Hans.lproj/'+m[2]+'";'))
        files[m[2]]=(m[1],uid)
    out=''.join(lines)
    for old,new in files.values():
        ref=old+' /* en */,'
        assert out.count(ref)==1,ref
        out=out.replace(ref,ref+'\n\t\t\t\t'+new+' /* zh-Hans */,')
    return out
def generate(base,dest):
    assert not dest.exists(), 'Use a new output directory'
    d=tables(base)
    t=load('zh-Hans')
    web=load('web')
    aliases=load('aliases')
    missing=set(v for table in d.values() for v in table.values())-t.keys()
    if missing:raise ValueError(sorted(missing))
    shutil.copytree(base,dest,symlinks=True,ignore=shutil.ignore_patterns('.svn','.git','build'))
    out=dest/'zh-Hans.lproj'
    out.mkdir()
    count=0
    for name,tab in d.items():
        z={}
        for k,v in sorted(tab.items()):
            validate(v,t[v])
            z[k]=t[v]
            count+=int(t[v]!=v)
        if name=='Localizable':
            for key,original in aliases.items():
                assert original in tab and key not in z
                z[key]=t[original]
        p=out/(name+'.strings')
        q=lambda s:json.dumps(s,ensure_ascii=False)
        p.write_text(''.join(f'{q(k)} = {q(v)};\n' for k,v in z.items()),encoding='utf-16')
        assert read(p)==z,p
    for name,repl in web.items():
        s=(base/'en.lproj'/name).read_text()
        html=s
        for a,b in repl.items():
            if html.count(a)!=1:raise ValueError(a)
            html=html.replace(a,b)
        pattern=r'<[?/]?\$[^>]*>|(?:onclick|href|src)="[^"]*"'
        assert re.findall(pattern,s)==re.findall(pattern,html)
        (out/name).write_text(html)
    project=Path('Bibdesk.xcodeproj/project.pbxproj')
    src=(base/project).read_text()
    new=patched(src,dict.fromkeys(p.name for p in out.iterdir()))
    (dest/project).write_text(new)
    subprocess.run(['plutil','-lint',str(dest/project)],check=True)
    Path('build/project.patch').write_text(''.join(difflib.unified_diff(src.splitlines(True),new.splitlines(True),'a/'+str(project),'b/'+str(project))))
    print(len(d),'tables',sum(map(len,d.values())),'keys',count,'changed',len(aliases),'aliases',len(web),'html')
if __name__=='__main__':
    Path('build').mkdir(exist_ok=True)
    generate(*(map(Path,sys.argv[1:]) if len(sys.argv)>1 else [root,Path('work/bibdesk')]))
