#!/usr/bin/env python3
import argparse,collections,hashlib,json,os,pathlib,sys
def find_duplicates(folder):
    groups=collections.defaultdict(list)
    for p in pathlib.Path(folder).rglob("*"):
        if p.is_file():
            h=hashlib.sha256(p.read_bytes()).hexdigest();groups[h].append({"path":str(p),"size":p.stat().st_size})
    dupes=[{"sha256":h,"files":v,"wasted_bytes":v[0]["size"]*(len(v)-1)} for h,v in groups.items() if len(v)>1]
    return {"folder":str(folder),"duplicate_groups":len(dupes),"wasted_bytes":sum(d["wasted_bytes"] for d in dupes),"duplicates":dupes}
def main():
    a=argparse.ArgumentParser();a.add_argument("folder");x=a.parse_args();r=find_duplicates(x.folder);print(json.dumps(r,indent=2));return 0
if __name__=="__main__":sys.exit(main())
