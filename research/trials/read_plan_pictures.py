"""Trial, December 2026: can the rooms of a floor plan be read from a picture without training a model?

    python -I research/trials/read_plan_pictures.py code/ml/data/swiss/swiss-dwellings-v3.0.0.zip

45 storeys of Swiss Dwellings v3.0.0 (CC BY 4.0) are drawn as clean pictures with walls, windows, doors and furniture. Rooms are then the
places at least `door` metres wide, grown back to the walls. Answer: about half of the rooms (overlap of 0.8 or more). Bedrooms are found
nearly always, bathrooms and corridors seldom, because they are hardly wider than a door. Real scans are worse than these drawings, so
nothing of this went into the program.
"""
import sys,zipfile,time,math
import pandas as pd,numpy as np,shapely
from shapely import wkt
from PIL import Image,ImageDraw
from scipy import ndimage as ni
z=zipfile.ZipFile(sys.argv[1]); name=[n for n in z.namelist() if n.endswith('geometries.csv')][0]
d=pd.read_csv(z.open(name),nrows=400_000,usecols=["site_id","building_id","floor_id","entity_type","entity_subtype","geometry"])
skip={"SHAFT","VOID","LIGHTWELL","OUTDOOR_VOID","AIR","TRANSPORT_SHAFT","NOT_DEFINED"}
PX=0.04
def frame(g):
    b=shapely.total_bounds(np.array([wkt.loads(t) for t in g.geometry])); m=1.5
    W,H=int((b[2]-b[0]+2*m)/PX)+1,int((b[3]-b[1]+2*m)/PX)+1
    return W,H,(lambda c:[((x-b[0]+m)/PX,H-(y-b[1]+m)/PX) for x,y in c])
def draw(g):
    W,H,pt=frame(g); im=Image.new('L',(W,H),255); dr=ImageDraw.Draw(im)
    for t,s,w in zip(g.entity_type,g.entity_subtype,g.geometry):
        if t=='separator':
            q=pt(wkt.loads(w).exterior.coords)
            dr.polygon(q,outline=0) if s=='RAILING' else dr.polygon(q,fill=0)
        elif t=='feature' and s in('TOILET','SINK','BATHTUB','KITCHEN','SHOWER'): dr.polygon(pt(wkt.loads(w).exterior.coords),outline=0)
    for t,s,w in zip(g.entity_type,g.entity_subtype,g.geometry):
        if t=='opening':
            p=wkt.loads(w); q=pt(p.exterior.coords); dr.polygon(q,fill=255)
            if s=='WINDOW': dr.polygon(q,outline=0)
            else:
                r=list(p.minimum_rotated_rectangle.exterior.coords)[:4]; a,bb,c=r[0],r[1],r[2]
                if math.dist(a,bb)<math.dist(bb,c): a,bb=bb,c
                L=math.dist(a,bb); ux,uy=(bb[0]-a[0])/L,(bb[1]-a[1])/L
                arc=[(a[0]+L*(ux*math.cos(k)-uy*math.sin(k)),a[1]+L*(uy*math.cos(k)+ux*math.sin(k))) for k in np.linspace(0,math.pi/2,16)]
                dr.line(pt(arc),fill=0,width=1); dr.line(pt([a,arc[-1]]),fill=0,width=1)
    return np.array(im),W,H,pt
def grow(lab,free,steps):
    for _ in range(steps):
        nxt=ni.maximum_filter(lab,size=3); new=(lab==0)&free&(nxt>0)
        if not new.any(): break
        lab=np.where(new,nxt,lab)
    return lab
def read(img,door):
    ink=img<128
    wall=ni.binary_opening(ink,np.ones((3,3)))
    # things drawn inside a room (furniture, text) touch no wall: forget them
    l,n=ni.label(ink,np.ones((3,3))); touch=np.zeros(n+1,bool); touch[np.unique(l[wall])]=True
    big=ni.find_objects(l); 
    for i,s in enumerate(big,1):
        if s and max(s[0].stop-s[0].start,s[1].stop-s[1].start)*PX>3: touch[i]=True
    line=touch[l]&ink
    dist=ni.distance_transform_edt(~line)*PX
    lab,n=ni.label(dist>door/2)
    lab=grow(lab,~line,int(door/2/PX)+4)
    left,k=ni.label((lab==0)&~line); size=ni.sum(np.ones_like(left),left,range(k+1))*PX*PX
    keep=np.where(size>0.8)[0]; 
    for j in keep[keep>0]: n+=1; lab[left==j]=n
    lab=grow(lab,~wall,12)
    out=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))
    return lab,out|{0},n
def score(g,door):
    img,W,H,pt=draw(g); lab,out,n=read(img,door)
    A=g[(g.entity_type=='area')&~g.entity_subtype.isin(skip)]; P=[wkt.loads(w) for w in A.geometry]
    # rooms with no wall between them are one room on a picture
    par=list(range(len(P)))
    def f(i):
        while par[i]!=i: i=par[i]
        return i
    for i in range(len(P)):
        for j in range(i): 
            if P[i].distance(P[j])<0.03 and P[i].buffer(.03).intersection(P[j].buffer(.03)).area>0.06*0.8: par[f(i)]=f(j)
    res=[]
    for i in range(len(P)):
        if f(i)!=i: continue
        mem=[k for k in range(len(P)) if f(k)==i]; im=Image.new('L',(W,H),0); dr=ImageDraw.Draw(im)
        for k in mem: dr.polygon(pt(P[k].exterior.coords),fill=255)
        t=np.asarray(im)>0; best=0
        for c in np.unique(lab[t]):
            if c in out: continue
            r=lab==c; best=max(best,(r&t).sum()/(r|t).sum())
        res.append((A.entity_subtype.iloc[i],sum(P[k].area for k in mem),len(mem),best))
    return res,len(set(np.unique(lab))-out)
groups=[g for _,g in d.groupby(["site_id","building_id","floor_id"]) if (g.entity_type=='area').sum()>=6][::9][:45]
for door in (0.9,1.0,1.1):
    t0=time.time(); al=[]; n=0
    for g in groups: r,k=score(g,door); al+=r; n+=k
    a=pd.DataFrame(al,columns=['use','area','parts','iou'])
    print('door',door,len(groups),'storeys',len(a),'rooms, read',n,'| IoU>=.8',round((a.iou>=.8).mean(),3),'>=.9',round((a.iou>=.9).mean(),3),'| s/storey',round((time.time()-t0)/len(groups),2))
print(a.assign(ok=a.iou>=.8).groupby('use').ok.agg(['mean','size']).sort_values('size',ascending=False).head(12))
