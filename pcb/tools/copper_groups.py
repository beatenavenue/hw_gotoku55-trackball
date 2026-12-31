# Independent copper connectivity: build polygons per copper layer from tracks, vias, pads and zone fills,
# merge touching shapes, and report which pads each pad of the chosen footprint reaches.
import pcbnew, sys
from shapely.geometry import Polygon, LineString, Point
from shapely.strtree import STRtree
T=pcbnew.ToMM
def poly_from_shape(sps):
    out=[]
    for i in range(sps.OutlineCount()):
        ol=sps.Outline(i); pts=[(T(ol.CPoint(j).x),T(ol.CPoint(j).y)) for j in range(ol.PointCount())]
        holes=[]
        for h in range(sps.HoleCount(i)):
            hl=sps.Hole(i,h); holes.append([(T(hl.CPoint(j).x),T(hl.CPoint(j).y)) for j in range(hl.PointCount())])
        if len(pts)>=3: out.append(Polygon(pts,holes).buffer(0))
    return out
import math
def arcpts(a,m,c,n=24):
    (x1,y1),(x2,y2),(x3,y3)=a,m,c
    d=2*(x1*(y2-y3)+x2*(y3-y1)+x3*(y1-y2))
    if abs(d)<1e-9: return [a,c]
    ux=((x1*x1+y1*y1)*(y2-y3)+(x2*x2+y2*y2)*(y3-y1)+(x3*x3+y3*y3)*(y1-y2))/d
    uy=((x1*x1+y1*y1)*(x3-x2)+(x2*x2+y2*y2)*(x1-x3)+(x3*x3+y3*y3)*(x2-x1))/d
    r=math.hypot(x1-ux,y1-uy)
    a1=math.atan2(y1-uy,x1-ux); a2=math.atan2(y2-uy,x2-ux); a3=math.atan2(y3-uy,x3-ux)
    def norm(t): return (t-a1)%(2*math.pi)
    ccw = norm(a2) < norm(a3)
    span = norm(a3) if ccw else -((a1-a3)%(2*math.pi))
    return [(ux+r*math.cos(a1+span*k/n), uy+r*math.sin(a1+span*k/n)) for k in range(n+1)]
def build(path, ref):
    b=pcbnew.LoadBoard(path)
    cu=[l for l in b.GetEnabledLayers().CuStack()]
    items=[]  # (layerset, geom, tag)
    for t in b.Tracks():
        if t.GetClass()=='PCB_VIA':
            c=Point(T(t.GetPosition().x),T(t.GetPosition().y))
            ring=c.buffer(T(t.GetWidth())/2); barrel=c.buffer(T(t.GetDrillValue())/2)
            items.append(({l for l in cu},barrel,('via',)))
            fl={l for l in cu if t.FlashLayer(l)}
            if fl: items.append((fl,ring,('via',)))
        else:
            pts=[(T(t.GetStart().x),T(t.GetStart().y)),(T(t.GetEnd().x),T(t.GetEnd().y))]
            if t.GetClass()=='PCB_ARC':
                pts=arcpts(pts[0],(T(t.GetMid().x),T(t.GetMid().y)),pts[1])
            g=LineString(pts).buffer(T(t.GetWidth())/2) if pts[0]!=pts[-1] or len(pts)>2 else Point(pts[0]).buffer(T(t.GetWidth())/2)
            items.append(({t.GetLayer()},g,('trk',)))
    for f in b.GetFootprints():
        for p in f.Pads():
            for l in cu:
                if p.IsOnLayer(l) and p.FlashLayer(l):
                    sps=pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(sps,l,0,pcbnew.FromMM(0.005))
                    for g in poly_from_shape(sps): items.append(({l},g,('pad',f.GetReference(),p.GetNumber(),str(p.GetNetname()))))
            if p.GetDrillSize().x>0 and p.GetAttribute()==pcbnew.PAD_ATTRIB_PTH:
                c=Point(T(p.GetPosition().x),T(p.GetPosition().y)).buffer(T(min(p.GetDrillSize().x,p.GetDrillSize().y))/2)
                for l in cu: items.append(({l},c,('pad',f.GetReference(),p.GetNumber(),str(p.GetNetname()))))
    for z in b.Zones():
        for l in z.GetLayerSet().CuStack():
            for g in poly_from_shape(z.GetFilledPolysList(l)): items.append(({l},g,('zone',str(z.GetNetname()))))
    # union-find; items on several layers (vias, THT pads) are split per layer and joined
    nodes=[]; parent=[]
    def find(a):
        while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
        return a
    def union(a,c): parent[find(a)]=find(c)
    owner={}
    for idx,(ls,g,tag) in enumerate(items):
        first=None
        for l in ls:
            nodes.append((l,g,idx)); parent.append(len(parent))
            if first is None: first=len(nodes)-1
            else: union(len(nodes)-1,first)
        owner[idx]=first
    # THT pads: same pad on several layers -> join
    padnodes={}
    for i,(l,g,idx) in enumerate(nodes):
        tag=items[idx][2]
        if tag[0]=='pad': padnodes.setdefault(tag[1:3],[]).append(i)
    for v in padnodes.values():
        for i in v[1:]: union(i,v[0])
    for l in cu:
        sub=[i for i,(ll,g,idx) in enumerate(nodes) if ll==l]
        geoms=[nodes[i][1] for i in sub]; tree=STRtree(geoms)
        for k,i in enumerate(sub):
            for j in tree.query(geoms[k]):
                jj=sub[j]
                if jj!=i and geoms[k].intersects(nodes[jj][1]): union(i,jj)
    groups={}
    for i,(l,g,idx) in enumerate(nodes):
        tag=items[idx][2]
        if tag[0]=='pad': groups.setdefault(find(i),set()).add(tag[1:])
    res={}
    for gset in groups.values():
        for (r,n,net) in gset:
            if r==ref: res.setdefault(n,set()).update({f'{a}.{c}' for a,c,_ in gset if a!=ref})
            # report any group that mixes nets (a short)
        nets={net for _,_,net in gset if net}
        if len(nets)>1: print('SHORT between nets',nets)
    return res
r=build(sys.argv[1], sys.argv[2])
for k in sorted(r, key=lambda s:(len(s),s)):
    print(f'pin {k}:', ' '.join(sorted(r[k]))[:300])
