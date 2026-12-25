#!/usr/bin/env python3
"""Render entry.png: grandpa asleep mid surprise-birthday. Flat illustration, supersampled."""
import math, random
from PIL import Image, ImageDraw, ImageFont

SS = 3
W = 1024
img = Image.new("RGB", (W*SS, W*SS), (255, 243, 222))
d = ImageDraw.Draw(img, "RGBA")
INK = (74, 48, 40)
def S(v): return v*SS
def box(x0,y0,x1,y1): return [S(x0),S(y0),S(x1),S(y1)]
def ell(x0,y0,x1,y1,fill,outline=INK,w=5):
    d.ellipse(box(x0,y0,x1,y1), fill=fill, outline=outline, width=S(w) if outline else 1)
def rrect(x0,y0,x1,y1,r,fill,outline=INK,w=5):
    d.rounded_rectangle(box(x0,y0,x1,y1), radius=S(r), fill=fill, outline=outline, width=S(w) if outline else 1)
def poly(pts,fill,outline=INK,w=5):
    p=[(S(x),S(y)) for x,y in pts]
    d.polygon(p, fill=fill)
    if outline: d.line(p+[p[0]], fill=outline, width=S(w), joint="curve")
def line(pts,fill,w=8):
    p=[(S(x),S(y)) for x,y in pts]
    d.line(p, fill=fill, width=S(w), joint="curve")
    for x,y in (pts[0],pts[-1]): ell(x-w/2,y-w/2,x+w/2,y+w/2,fill,outline=None)
def arc(x0,y0,x1,y1,a0,a1,fill=INK,w=6):
    d.arc(box(x0,y0,x1,y1), a0, a1, fill=fill, width=S(w))
def circ(cx,cy,r,fill,outline=INK,w=5): ell(cx-r,cy-r,cx+r,cy+r,fill,outline,w)
def font(sz,bold=True):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, S(sz))
def text(cx,cy,s,sz,fill,anchor="mm"):
    d.text((S(cx),S(cy)), s, font=font(sz), fill=fill, anchor=anchor)

# ---------- room ----------
for y in range(0,760,4):
    t=y/760; c=(int(255-18*t),int(240-34*t),int(214-40*t))
    d.rectangle(box(0,y,W,y+4), fill=c)
d.rectangle(box(0,760,W,W), fill=(196,138,92))
for i in range(9): line([(0,792+i*28),(W,792+i*28)],(172,114,72),3)
for x in range(-200,1200,180): line([(x,760),(x-90,W)],(172,114,72),3)
line([(0,760),(W,760)],INK,5)
ell(190,820,834,985,(214,84,84),w=5)
ell(240,845,784,962,(238,166,120),outline=None)
ell(300,868,724,940,(250,220,170),outline=None)

# bunting
def bunting(x0,y0,x1,y1,sag,cols):
    pts=[]
    for i in range(41):
        t=i/40; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t+sag*math.sin(math.pi*t); pts.append((x,y))
    line(pts,INK,4)
    for i in range(9):
        t=(i+0.5)/9; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t+sag*math.sin(math.pi*t)
        poly([(x-26,y),(x+26,y),(x,y+52)],cols[i%len(cols)],w=4)
bunting(-10,28,430,10,66,[(232,84,84),(245,183,49),(64,160,160),(240,120,170)])
bunting(594,10,1034,28,66,[(64,160,160),(240,120,170),(232,84,84),(245,183,49)])

# banner
rrect(272,58,752,150,26,(255,252,240),w=6)
for x in (300,724): circ(x,74,7,(245,183,49),w=3)
text(512,106,"HAPPY BIRTHDAY!",44,(178,44,54))

# balloons behind
def balloon(cx,cy,r,col):
    ell(cx-r*0.82,cy-r,cx+r*0.82,cy+r,col,w=5)
    ell(cx-r*0.45,cy-r*0.62,cx-r*0.08,cy-r*0.15,(255,255,255,150),outline=None)
    poly([(cx-9,cy+r-2),(cx+9,cy+r-2),(cx,cy+r+16)],col,w=4)
balloon(92,238,62,(232,84,84)); balloon(168,196,54,(64,160,160)); balloon(70,340,48,(245,183,49))
balloon(932,238,62,(64,160,160)); balloon(856,196,54,(240,120,170)); balloon(954,340,48,(232,84,84))

# confetti frozen in air
random.seed(7)
for _ in range(46):
    x,y=random.uniform(40,984),random.uniform(170,700)
    if 330<x<700 and 260<y<780: continue
    c=random.choice([(232,84,84),(245,183,49),(64,160,160),(240,120,170),(110,170,90)])
    a=random.uniform(0,3.14); line([(x-8*math.cos(a),y-8*math.sin(a)),(x+8*math.cos(a),y+8*math.sin(a))],c,6)

SKIN=(248,196,150); SKIN2=(232,164,116); SKIN3=(196,128,86)

# ---------- kids peeking behind chair ----------
def kid(cx,cy,skin,hair,shirt):
    circ(cx,cy,46,skin,w=5)
    arc(cx-46,cy-50,cx+46,cy+30,180,360,hair,26)  # hair cap
    circ(cx-16,cy+2,5,INK,outline=None); circ(cx+16,cy+2,5,INK,outline=None)
    ell(cx-11,cy+16,cx+11,cy+36,(150,60,55),w=4)  # O mouth
    circ(cx-24,cy+30,15,skin,w=4); circ(cx+24,cy+30,15,skin,w=4)  # hands over mouth
kid(322,318,SKIN3,(50,36,30),(245,183,49))
kid(704,318,SKIN,(110,70,40),(110,170,90))
# party hats on the peeking kids
poly([(300,286),(322,214),(346,284)],(240,120,170),w=4); circ(322,210,11,(64,160,160),w=3)
poly([(682,286),(704,214),(728,284)],(245,183,49),w=4); circ(704,210,11,(232,84,84),w=3)

# ---------- armchair ----------
ell(268,238,756,830,(255,226,160,110),outline=None)  # warm glow behind sleeper
ell(320,880,704,930,(0,0,0,60),outline=None)
rrect(332,300,692,790,90,(38,128,128),w=7)
rrect(366,336,658,760,70,(52,150,148),outline=None)
for x in range(400,650,50):
    for y in range(390,730,64): circ(x,y,6,(38,128,128),outline=None)
rrect(300,560,428,800,55,(38,128,128),w=7)   # left arm
rrect(596,560,724,800,55,(38,128,128),w=7)   # right arm
rrect(318,548,414,640,42,(64,168,164),w=5)
rrect(610,548,706,640,42,(64,168,164),w=5)
for x in (356,668): poly([(x-16,790),(x+16,790),(x+10,852),(x-10,852)],(120,78,50),w=5)

# ---------- grandpa ----------
# legs + slippers (splayed, relaxed)
line([(452,730),(420,830)],(92,86,120),58); line([(572,730),(606,830)],(92,86,120),58)
ell(356,822,466,872,(178,44,54),w=6); ell(558,822,668,872,(178,44,54),w=6)
ell(356,822,410,872,(240,220,190),w=5); ell(614,822,668,872,(240,220,190),w=5)
# belly / cardigan
ell(378,452,646,762,(168,72,64),w=7)
poly([(462,470),(562,470),(512,610)],(250,240,214),w=5)  # shirt V
for y in (560,620,680): circ(512,y,9,(245,183,49),w=3)
arc(430,520,594,730,20,160,(140,54,50),6)
# plaid blanket over lap
poly([(414,658),(610,658),(642,768),(382,768)],(84,128,178),w=6)
line([(394,736),(630,736)],(245,183,49),10)
line([(402,712),(622,712)],(120,165,210),8)
for x in range(398,634,26): line([(x,768),(x,786)],(245,183,49),5)
# arms resting on chair arms
line([(410,520),(362,612)],(168,72,64),52); line([(614,520),(662,612)],(168,72,64),52)
circ(360,622,30,SKIN,w=5); circ(664,622,30,SKIN,w=5)
for dx in (-16,0,16):
    line([(360+dx,640),(360+dx,662)],INK,4); line([(664+dx,640),(664+dx,662)],INK,4)
# head, tilted asleep
circ(512,392,98,SKIN,w=7)
circ(416,404,24,SKIN,w=5); circ(608,404,24,SKIN,w=5)  # ears
for cx,cy,r in [(428,330,34),(420,378,30),(596,330,34),(604,378,30)]: circ(cx,cy,r,(245,245,242),w=4)  # white side hair
arc(452,300,572,392,195,345,(245,245,242),14)  # wispy top hair
# party hat slipped sideways over forehead (the second-glance detail)
poly([(448,318),(392,196),(512,262)],(245,183,49),w=6)
line([(430,272),(478,292)],(232,84,84),14); line([(414,232),(456,252)],(64,160,160),14)
circ(392,192,20,(232,84,84),w=5)
# closed eyes, brows, nose, mustache, open snoring mouth
arc(446,382,492,414,15,165,INK,7); arc(532,382,578,414,15,165,INK,7)
arc(442,356,496,388,200,335,(245,245,242),12); arc(528,356,582,388,205,340,(245,245,242),12)
ell(494,398,532,446,SKIN2,w=5)
ell(452,438,512,478,(245,245,242),w=4); ell(512,438,572,478,(245,245,242),w=4)  # mustache
ell(486,466,540,516,(140,54,50),w=5)  # open mouth
ell(498,492,528,514,(240,120,140),outline=None)  # tongue
circ(448,432,17,(244,150,140,170),outline=None); circ(576,432,17,(244,150,140,170),outline=None)
# glasses askew, sliding down nose
arc(440,376,500,436,0,360,(60,60,70),6); arc(524,388,584,448,0,360,(60,60,70),6)
line([(500,398),(524,410)],(60,60,70),6)
# Zzz ascending
for (x,y,sz) in [(614,322,46),(642,270,60),(674,206,78)]:
    text(x,y,"Z",sz,(52,80,150))
# drool bubble at mouth corner
circ(548,478,13,(190,225,245,200),w=3); circ(544,472,4,(255,255,255),outline=None)

# ---------- left: daughter tiptoeing with cake, finger to lips ----------
ell(96,884,300,922,(0,0,0,55),outline=None)
line([(196,742),(176,852)],SKIN2,34); line([(232,742),(262,838)],SKIN2,34)  # tiptoe legs
ell(138,848,196,876,(74,48,40),w=4); ell(240,830,300,858,(74,48,40),w=4)  # toe shoes
rrect(192,462,228,528,10,SKIN2,w=4)  # neck
poly([(158,520),(262,520),(292,756),(128,756)],(232,110,90),w=6)  # dress
arc(178,500,242,552,0,180,(255,240,214),12)  # collar
for x,y in [(180,600),(230,650),(190,700),(248,580)]: circ(x,y,10,(255,240,214),outline=None)
line([(252,556),(262,596)],SKIN2,30)  # arm carrying cake
line([(170,562),(206,596)],SKIN2,27)  # other hand under tray
circ(170,562,24,(232,110,90),w=4)  # sleeve
circ(210,414,56,SKIN2,w=6)
circ(210,352,30,(70,44,34),w=5)  # bun
arc(154,356,266,452,180,360,(70,44,34),34)
poly([(176,366),(196,286),(232,354)],(64,160,160),w=5); circ(196,282,14,(245,183,49),w=4)  # party hat
circ(232,412,6,INK,outline=None); circ(196,412,6,INK,outline=None)  # wide eyes toward grandpa
arc(216,388,248,410,200,330,INK,5)
ell(204,438,228,462,(150,60,55),w=4)

circ(168,436,13,(244,150,140,170),outline=None)
# cake on tray
ell(182,592,346,622,(200,205,215),w=5)
rrect(200,528,340,600,14,(250,240,214),w=5)
rrect(200,528,340,556,14,(240,120,170),w=4)
for x in range(218,338,30): circ(x,556,11,(240,120,170),outline=None)
rrect(222,478,318,532,12,(255,252,240),w=5); rrect(222,478,318,500,12,(232,84,84),w=4)
for i,x in enumerate((242,270,298)):
    line([(x,478),(x,442)],(64,160,160) if i!=1 else (245,183,49),10)
    ell(x-9,408,x+9,442,(255,170,40),w=3); ell(x-4,420,x+4,440,(255,230,150),outline=None)

rrect(22,468,192,528,26,(255,252,240),w=4)
poly([(160,474),(188,458),(136,488)],(255,252,240),w=4)
text(107,499,"surprise…!",26,(178,44,54))
# ---------- right: son frozen mid-blow, balloons + gift ----------
ell(724,884,928,922,(0,0,0,55),outline=None)
poly([(786,740),(830,740),(820,856),(776,856)],(70,80,110),w=5)
poly([(836,740),(880,740),(902,842),(860,852)],(70,80,110),w=5)
ell(750,848,808,876,(74,48,40),w=4); ell(862,830,922,858,(74,48,40),w=4)
rrect(813,486,849,524,10,SKIN3,w=4)  # neck
rrect(764,512,898,756,34,(70,120,190),w=6)  # shirt
poly([(812,512),(850,512),(831,542)],(255,240,214),w=4)  # collar
for y in (580,640,700): circ(831,y,8,(255,240,214),outline=None)
line([(884,556),(922,452)],SKIN3,30)  # arm up holding balloon strings
line([(922,452),(932,300)],INK,4); line([(922,452),(856,252)],INK,4); line([(922,452),(954,390)],INK,4)
circ(922,448,20,SKIN3,w=5)
line([(778,556),(734,648)],SKIN3,30)  # arm down with gift
rrect(690,640,778,728,10,(245,183,49),w=6)
line([(734,640),(734,728)],(232,84,84),14); line([(690,684),(778,684)],(232,84,84),14)
arc(708,608,734,640,180,360,(232,84,84),8); arc(734,608,760,640,180,360,(232,84,84),8)
circ(831,438,56,SKIN3,w=6)
arc(775,380,887,476,180,360,(40,32,28),32)
poly([(800,392),(824,306),(858,376)],(232,84,84),w=5); circ(824,302,14,(64,160,160),w=4)
circ(806,436,6,INK,outline=None); circ(842,436,6,INK,outline=None)
arc(788,412,820,434,200,330,INK,5); arc(830,412,862,434,200,330,INK,5)
# party blower drooping, unfurled halfway then limp
line([(820,470),(756,486)],(240,120,170),15)
line([(756,486),(736,524)],(240,120,170),13)
circ(734,532,11,(245,183,49),w=4)
circ(866,460,13,(244,150,140,170),outline=None)

# cat asleep foreground, tiny party hat (warm echo)
ell(92,892,272,976,(120,110,125),w=5)
arc(190,906,232,958,300,60,(90,80,95),7); arc(222,910,262,958,300,60,(90,80,95),7)
circ(140,928,36,(120,110,125),w=5)
poly([(116,906),(126,872),(146,900)],(120,110,125),w=4); poly([(150,900),(168,872),(174,906)],(120,110,125),w=4)
poly([(128,884),(144,830),(166,880)],(240,120,170),w=4); circ(144,826,10,(245,183,49),w=3)
arc(118,922,142,940,15,165,INK,5); arc(150,922,174,940,15,165,INK,5)
arc(196,918,286,978,300,80,(120,110,125),16)
text(286,884,"z",34,(52,80,150)); text(316,852,"z",44,(52,80,150))

img = img.resize((W,W), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
