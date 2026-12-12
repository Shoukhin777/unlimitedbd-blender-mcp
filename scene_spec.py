# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import math
def scalar(x,lo,hi):
    if type(x) not in (int,float) or not math.isfinite(x) or not lo<=x<=hi:raise ValueError("invalid scalar")
    return float(x)
def vec(x,lo,hi):
    if not isinstance(x,list) or len(x)!=3:raise ValueError("vector required")
    return [scalar(v,lo,hi) for v in x]
def run(d):
    if set(d)!={"width","height","objects"}:raise ValueError("unknown scene fields")
    w=num(d["width"],64,512);h=num(d["height"],64,512);seen=set();objects=[]
    for x in rows(d["objects"],32):
        if set(x)!={"id","kind","position","size","color"}:raise ValueError("unknown object fields")
        i=ident(x["id"]);k=x["kind"]
        if i in seen or k not in ("cube","sphere","cylinder"):raise ValueError("invalid object")
        seen.add(i);objects.append({"id":i,"kind":k,"position":vec(x["position"],-4,4),"size":scalar(x["size"],0.1,2),"color":vec(x["color"],0,1)})
    if not objects:raise ValueError("objects required")
    return {"width":w,"height":h,"objects":objects,"object_count":len(objects)}
