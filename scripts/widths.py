from extract import Path,root,tables,json,subprocess
import xml.etree.ElementTree as ET,csv
t=json.load(open('locale/zh-Hans.json'))
buttons=[]
for n,table in tables(root).items():
    x=root/'Base.lproj'/(n+'.xib')
    if not x.is_file():continue
    for b in ET.parse(x).iter('button'):
        c=b.find('buttonCell')
        r=b.find("rect[@key='frame']")
        if c is None or r is None: continue
        s=table.get(c.get('id')+'.title')
        if not s: continue
        buttons.append([n,c.get('id'),float(r.get('width')),c.get('type'),s,t[s]])
measure=subprocess.run(['build/probe',str(Path('build/BibDesk-CN-Preview.app').resolve()),'zh-Hans','measure','-AppleLanguages','("zh-Hans",en)'],input=''.join(s.replace('\n',' ')+'\n' for row in buttons for s in row[-2:]),text=True,capture_output=True,check=True)
widths=iter(map(float,measure.stdout.splitlines()))
for b in buttons:
    a,z=next(widths),next(widths)
    spare=b[2]-z-(18 if b[3] in ('radio','check') else 20)
    b.extend([a,z,round(spare,1)])
    if spare<0:print(b)
with open('build/buttons.csv','w',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['界面','对象','宽度','类型','英文','中文','英文宽度','中文宽度','估计余量']);w.writerows(buttons)
print('buttons',len(buttons))
