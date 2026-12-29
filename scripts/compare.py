"""Compare English source snapshots. Report translation review items as JSON."""
from extract import tables,Path,sys,json
from localize import load,validate
def compare(old,new,translations):
    report=[]
    for name in sorted(old.keys() | new.keys()):
        a,b=old.get(name,{}),new.get(name,{})
        for k in sorted(a.keys() | b.keys()):
            before,after=a.get(k),b.get(k)
            flags=[]
            if before is None:flags.append('added')
            elif after is None:flags.append('removed')
            elif before!=after:flags.append('changed')
            if after is not None:
                if after not in translations:flags.append('missing')
                else:
                    try:validate(after,translations[after])
                    except ValueError:flags.append('format')
            if flags:report.append(dict(table=name,key=k,old=before,new=after,flags=flags))
    return report
if __name__=='__main__':
    old,new=map(lambda s:tables(Path(s)),sys.argv[1:])
    assert old and new
    report=compare(old,new,load('zh-Hans'))
    print(json.dumps(report,ensure_ascii=False,indent=2))
    sys.exit(int(bool(report)))
