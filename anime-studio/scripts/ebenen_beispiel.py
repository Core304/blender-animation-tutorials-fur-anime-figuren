"""ebenen_beispiel - so wurde ein fertiges Figurenbild fuer angriff_film.py zerlegt. python ebenen_beispiel.py bild.png held.npz

Alle Koordinaten sind in EINEM Bild (941 x 1672) von Hand abgelesen: UA = Unterarm, hk = Haarbereich, Zwickel, Wind-Gewicht G.
Fuer eine neue Figur: Bild mit Raster ansehen, Punkte neu ablesen, Ergebnis auf farbigem Grund pruefen.
"""
import sys

import cv2,numpy as np,ebenen as eb
im,aus,lab,st,bg=eb.freistellen(sys.argv[1],1560,(84,106,140))
for p in ((560,675),(400,1450)): aus|=lab==lab[p[1],p[0]]
Z=[]
hell=(np.abs(im.astype(np.float32)-bg).max(2)<30)
for (x,y) in ((356,48),(441,26),(345,165),(545,203),(321,115),(549,150),(384,186),(397,190)):
    ys,xs=np.where(hell[y-9:y+10,x-9:x+10]&~aus[y-9:y+10,x-9:x+10])
    if len(ys):
        k=np.hypot(ys-9,xs-9).argmin(); Z.append((int(x-9+xs[k]),int(y-9+ys[k])))
n0=aus.sum(); aus=eb.zwickel(im,aus,Z); print('zwickel',Z,aus.sum()-n0)
E=eb.saubere_ebene(im,~aus,bg)
UA=[(100,740),(122,700),(136,683),(144,664),(160,647),(186,636),(212,651),(233,673),(231,694),(224,722),(204,760),(200,840),(216,880),(212,930),(190,952),(90,952),(90,800)]
yy,xx=np.mgrid[0:E.shape[0],0:E.shape[1]]; df=np.abs(im.astype(np.float32)-bg).max(2)
for (px,py,r) in ((356,48,7),(441,26,7),(346,163,9),(321,115,8),(316,107,5),(318,122,5),(545,204,6),(384,188,5),(399,200,5)):
    E*=np.where(np.hypot(xx-px,yy-py)<r,np.clip((df-45)/60,0,1),1)[...,None].astype(np.float32)
arm=eb.schneide(E,UA)
n_,l_,s_,_=cv2.connectedComponentsWithStats((arm[...,3]>.02).astype(np.uint8))
nur=cv2.dilate((l_==1+s_[1:,4].argmax()).astype(np.uint8),np.ones((3,3)))[...,None].astype(np.float32)      # Splitter vom Hosenbein bleiben beim Koerper
arm=arm*nur; rumpf=E-arm
# Haarmaske: dunkle/cremefarbene Pixel im Kopfbereich ausserhalb des Gesichts
hk=np.zeros(E.shape[:2],np.uint8)
cv2.fillPoly(hk,[np.array([(262,0),(590,0),(590,190),(545,232),(536,205),(541,160),(532,122),(508,128),(498,150),(488,120),(474,98),(456,84),(440,96),(428,112),(424,140),(410,136),(400,150),(398,172),(412,184),(430,214),(300,214),(262,120)],np.int32)],255,cv2.LINE_AA)
cv2.fillPoly(hk,[np.array([(526,112),(566,120),(566,240),(526,236),(518,205),(520,150)],np.int32)],255,cv2.LINE_AA)
rgb=E[...,:3]/np.maximum(E[...,3:],1e-3); mx,mn=rgb.max(2),rgb.min(2); sat=(mx-mn)/np.maximum(mx,1e-3)
hm=(hk/255.)*np.clip((.42-sat)/.12,0,1); hm=cv2.GaussianBlur(hm.astype(np.float32),(0,0),.7)
L=cv2.bilateralFilter(rgb.mean(2).astype(np.float32),9,.06,4)
# Feuerhaar: Tonwert neu eingefaerbt
def lut(x,st):
    xs=[s[0] for s in st]; return np.dstack([np.interp(x,xs,[s[1][i] for s in st]) for i in range(3)]).astype(np.float32)
LL=L
print('haarwerte',np.percentile(L[(hm>.8)&(E[...,3]>.9)],[2,10,25,50,75,90,97]).round(3))
fh=lut(LL,[(0,(.62,.12,.02)),(.105,(.70,.15,.02)),(.14,(1,.47,.06)),(.19,(1,.55,.09)),(.24,(1,.78,.25)),(.55,(1,.92,.5)),(1,(1,1,.9))])
ri=np.clip((E[...,3]-cv2.erode(E[...,3],np.ones((3,3))))*1.6,0,1)[...,None]; fh=fh*(1-ri)+np.array([.28,.04,.02],np.float32)*ri
F=E.copy(); F[...,:3]=E[...,:3]*(1-hm[...,None])+fh*E[...,3:]*hm[...,None]
feuer=np.clip(F-arm,0,1)
H,W=E.shape[:2]; y,x=np.mgrid[0:H,0:W].astype(np.float32)
d=np.hypot((x-440)*.9,y-140); g=np.clip((d-85)/90,0,1)*np.clip((225-y)/40,0,1)
band=np.clip((y-740)/300,0,1)*np.clip((x-232)/16,0,1)*np.clip((330-x)/16,0,1)*np.clip((1090-y)/30,0,1)
kr=np.exp(-(((x-320)/60)**2+((y-245)/30)**2))*.35
G=np.maximum(g,np.maximum(band*1.1,kr)).astype(np.float32)
def kontur(e,b=7):
    a=e[...,3]; r=np.clip((a-cv2.erode(a,cv2.getStructuringElement(2,(b,b))))*1.4,0,1); r=cv2.GaussianBlur(r,(0,0),.8)[...,None]*a[...,None]
    e=e.copy(); e[...,:3]=e[...,:3]*(1-r)+np.array([.20,.03,.04],np.float32)*r; return e
np.savez(sys.argv[2],kopf=eb.gross(E,4,(262,0,602,300))[0],kopff=kontur(eb.gross(feuer,4,(262,0,602,300))[0]),faustg=eb.gross(arm,4,(90,630,250,960))[0],arm=arm,rumpf=rumpf,feuer=feuer,ganz=E,G=G)
