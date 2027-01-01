"""Builds data/addr tiles from AMDSP address shapefile .dbf files (lat/long fields).
Usage: python3 -I tools/build_addr.py OUTDIR file1.dbf [file2.dbf ...]   (use - to read one .dbf from stdin, e.g. 7z e -so parts.7z.001 | ...)
Leaves out records marked a_security != 0 and the phone field."""
import struct,sys,json,os,collections
out=sys.argv[1];os.makedirs(out,exist_ok=True)
cells=collections.defaultdict(list);seen=set();n_in=n_out=0;dates={}
for path in sys.argv[2:]:
  f=sys.stdin.buffer if path=='-' else open(path,'rb')
  h=f.read(32);n,hl,rl=struct.unpack('<IHH',h[4:12]);hd=h+f.read(hl-32);fl=[]
  for j in range(32,hl-1,32):
    d=hd[j:j+32]
    if d[0]==0x0D:break
    fl.append((d[:11].split(b'\0')[0].decode(),d[16]))
  off={};o=1
  for nm,L in fl:off[nm]=(o,L);o+=L
  g=lambda r,k:r[off[k][0]:off[k][0]+off[k][1]].decode('utf-8','replace').strip()
  for i in range(n):
    r=f.read(rl)
    if len(r)<rl:break
    n_in+=1
    if r[:1]==b'*':continue
    try:
      if int(g(r,'a_security') or 0)!=0:continue
      lat=float(g(r,'latitude'));lng=float(g(r,'longitude'))
    except ValueError:continue
    if not(48.9<lat<60.1 and -120.1<lng<-109.9):continue
    num=(g(r,'addnum_pre')+g(r,'add_number')+g(r,'addnum_suf')).strip()
    st=g(r,'a_st_name')
    if not num or num=='0' or not st:continue
    unit=g(r,'unit');mem=g(r,'a_member');du=g(r,'dateupdate')
    key=(round(lat,5),round(lng,5),num,st,unit)
    if key in seen:continue
    seen.add(key)
    if du>dates.get(mem,''):dates[mem]=du
    cx=int((lng+120)*10);cy=int((lat-49)*10)
    cells[(cx,cy)].append((round(lat,5),round(lng,5),num,st,unit,mem))
    n_out+=1
idx={}
for (cx,cy),pts in cells.items():
  S=sorted({p[3] for p in pts});M=sorted({p[5] for p in pts});si={s:i for i,s in enumerate(S)};mi={m:i for i,m in enumerate(M)}
  a=[[p[0],p[1],p[2],si[p[3]],mi[p[5]]]+([p[4]] if p[4] else []) for p in pts]
  json.dump({'s':S,'m':[[m,dates.get(m,'')] for m in M],'a':a},open(f'{out}/{cx}_{cy}.json','w'),separators=(',',':'))
  idx[f'{cx}_{cy}']=len(pts)
json.dump({'v':1,'cell':0.1,'src':'AMDSP','cells':idx},open(f'{out}/index.json','w'),separators=(',',':'))
print('read',n_in,'kept',n_out,'cells',len(idx))
