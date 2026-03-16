#!/usr/bin/env python3
"""Union-Find (Disjoint Set) with path compression and union by rank."""
import argparse, json, os
class UnionFind:
    def __init__(self): self.parent={}; self.rank={}
    def find(self, x):
        self.parent.setdefault(x, x); self.rank.setdefault(x, 0)
        if self.parent[x]!=x: self.parent[x]=self.find(self.parent[x])
        return self.parent[x]
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx==ry: return False
        if self.rank[rx]<self.rank[ry]: rx,ry=ry,rx
        self.parent[ry]=rx
        if self.rank[rx]==self.rank[ry]: self.rank[rx]+=1
        return True
    def connected(self, x, y): return self.find(x)==self.find(y)
    def components(self):
        groups={}
        for x in self.parent: groups.setdefault(self.find(x),[]).append(x)
        return list(groups.values())
def main():
    p=argparse.ArgumentParser(); p.add_argument("--db", default="uf.json")
    sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("union"); a.add_argument("a"); a.add_argument("b")
    a=sub.add_parser("find"); a.add_argument("x")
    a=sub.add_parser("connected"); a.add_argument("a"); a.add_argument("b")
    sub.add_parser("components")
    args=p.parse_args()
    uf=UnionFind()
    if os.path.exists(args.db):
        d=json.load(open(args.db)); uf.parent=d["parent"]; uf.rank={k:int(v) for k,v in d["rank"].items()}
    if args.cmd=="union": print("merged" if uf.union(args.a, args.b) else "already connected")
    elif args.cmd=="find": print(uf.find(args.x))
    elif args.cmd=="connected": print("yes" if uf.connected(args.a, args.b) else "no")
    elif args.cmd=="components":
        for c in uf.components(): print(", ".join(c))
    json.dump({"parent":uf.parent,"rank":uf.rank}, open(args.db,"w"))
if __name__ == "__main__": main()
