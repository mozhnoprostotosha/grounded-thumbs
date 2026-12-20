import importlib.util,sys
sys.path.insert(0,'/mnt/project-files/youtube/dark-src3')
def _ld(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
_m76=_ld('m76','/mnt/project-files/youtube/dark-src3/specs/76.py')
_m77=_ld('m77p','/mnt/project-files/youtube/dark-src3/specs/77proof2.py')
g=dict(_m76.__dict__);g.update({k:v for k,v in _m77.__dict__.items() if not k.startswith('_')})
globals().update({k:v for k,v in g.items() if not k.startswith('_') and k not in ('SCENES','ANIM','STILLS')})
SKIN=(60,44,40,255)
def ph(state,finger,txt="APPOINTMENTS"):
    o=[R(700,120,1220,1000,(30,32,38,255)),R(724,170,1196,950,(236,232,222,255))]
    o+=[("text",dict(s=txt,x=960,y=230,px=44,c=DARK)),R(760,300,1160,420,(214,208,196,255)),("text",dict(s="THU 8:40  CHECK-UP",x=960,y=360,px=38,c=DARK))]
    if state==0: o+=[R(780,560,1140,690,(207,169,104,255)),("text",dict(s="BOOK",x=960,y=625,px=72,c=DARK))]
    elif state==1: o+=[R(780,560,1140,690,(120,170,120,255)),("text",dict(s="CONFIRMED",x=960,y=625,px=64,c=DARK)),("text",dict(s="THU 8:40",x=960,y=760,px=70,c=DARK))]
    else: o+=[R(724,170,1196,950,(14,14,18,255))]
    if finger==1: o+=[R(930,820,1010,1000,SKIN),("disc",dict(x=970,y=815,r=40,c=SKIN))]
    if finger==2: o+=[R(930,690,1010,1000,SKIN),("disc",dict(x=970,y=690,r=40,c=SKIN))]
    return o
def CL(state,**kw): return sc(WARM,["wall",{}],ph(state,kw.get('f',0)),0,0.0)
def TB(items,pal=WARM,pan=10,man=0.7,elbow=False,clk=None,extra=None,room=KIT):
    o=[*table(600,1400),*chair(450),*(m_elb(450) if elbow else isit(450,950,520,man)),*(extra or []),*items]
    if clk: o+=[("clock",dict(x=1500,y=380,r=105,hh=clk[0],mm=clk[1]))]
    return sc(pal,room,o,pan,0.1)
def m_elb(x): return [*isit(x,950,520,0.9),R(x-150,655,x-60,682,DARK),R(x-120,625,x-90,682,DARK)]
def lay(x,top=760,w=150,h=22,c=(40,42,50,255)): return [R(x,top-h,x+w,top,c)]
OFC=["room",dict(floor=980,seed=190)]
def desk(): return [R(500,740,1500,764,WOOD),R(520,764,544,980,WOOD),R(1456,764,1480,980,WOOD)]
def lap(x,y=740): return [R(x,y-120,x+240,y,(44,48,58,255)),R(x-10,y,x+250,y+10,(80,84,92,255))]
def cardl(s,x,y,w=420,h=110): return [R(x,y,x+w,y+h,(236,230,214,255)),("text",dict(s=s,x=x+w/2,y=y+h/2,px=34,c=DARK))]
def shed(): return WALLT
def car_int(x=700): return [R(300,720,1700,980,(34,38,48,255)),R(1000,520,1100,720,(60,64,76,255)),("disc",dict(x=1050,y=640,r=90,c=(50,52,60,255)))]
def crown(): pass
def wait_room():
    return [R(300,860,1000,890,(70,80,100,255)),R(320,890,340,980,STEEL),R(960,890,980,980,STEEL),R(1300,420,1700,700,(190,196,200,255)),("clock",dict(x=1000,y=330,r=100,hh=8,mm=40))]
def exam_bench(): return [R(600,830,1100,860,(200,200,196,255)),R(630,860,650,980,STEEL),R(1050,860,1070,980,STEEL),R(620,826,1080,834,PAPER)]
# entries: key -> (category, scene)
E={
0:('M',CL(0,f=1)),
2:('M',CL(2)),
3:('M',TB([*lay(900,760,180,16)],elbow=True,clk=(8,55))),
5:('S',TB([*cardl("6 WEEKS",900,620,300,90)],man=0.5,clk=(8,56))),
7:('M',sc(DUSK,OFC,[*desk(),*lap(700),*isit(900,950,480,0.4),("disc",dict(x=1300,y=700,r=0))][:-1],-10,0.1)),
9:('M',TB([*lay(900,760,180,16)],elbow=True)),
10:('S',TB([],man=0.3,clk=(8,57))),
11:('M',CL(0,f=1)),
13:('M',sc(WARM,KIT,[*isaac(900,1000,660,0.3),("woman",dict(x=1300,y=1000,h=620,lean=-0.3)),R(1500,700,1900,720,WOOD),R(1540,670,1600,700,(180,176,168,255)),R(1700,660,1760,700,(90,70,50,255))],10,0.1)),
15:('M',sc(WARM,KIT,[*isaac(900,1000,660,0.1),("woman",dict(x=1300,y=1000,h=620,lean=-0.3)),R(1500,700,1900,720,WOOD),lt("BOOKED?",150,40,CC)],-10,0.1)),
16:('M',sc(WARM,KIT,[*isaac(850,1000,660,0.6),("woman",dict(x=1300,y=1000,h=620,lean=-0.2)),R(1500,700,1900,720,WOOD)],10,0.1)),
19:('S',sc(WARM,KIT,[*isaac(850,1000,660,0.2),("woman",dict(x=1300,y=1000,h=620,lean=-0.2)),R(1500,700,1900,720,WOOD)],-10,0.1)),
21:('M',sc(WARM,KIT,[*isaac(1000,1000,660,0.4),("woman",dict(x=1300,y=1000,h=620,lean=-0.4)),R(1100,740,1180,760,(200,180,60,255)),R(1500,700,1900,720,WOOD)],10,0.1)),
22:('M',sc(DUSK,["room",dict(floor=980,seed=191)],[("door",dict(x=1100,y=980,h=640,w=300,open=0.8,light=True)),*isaac(900,1000,660,0.5)],-10,0.1)),
23:('M',TB([*lay(850,760,200,16,(236,230,214,255))],pal=NIGHT,clk=(10,40),man=0.6)),
25:('M',TB([lt("TIME OFF WORK",150,40,CC)],pal=NIGHT,clk=(10,41))),
26:('M',sc(NIGHT,KIT,[*wait_room(),*isit(650,950,480,0.5)],10,0.1)),
27:('M',TB([lt("DESCRIBE A COUGH?",150,40,CC)],pal=NIGHT,clk=(10,42),elbow=True)),
28:('S',TB([],pal=NIGHT,clk=(10,43),man=0.3)),
29:('M',TB([*lay(850,760,200,16,(236,230,214,255)),R(1000,720,1100,760,(200,90,70,255))],pal=NIGHT,clk=(10,44),man=0.8)),
30:('S',sc(WARM,["room",dict(floor=980,seed=170)],[*WALLT,*isaac(700,1000,660,0.2),lt("ILLUSTRATION: EXAMPLE CONSTRAINTS",150,40,GR)],-10,0.1)),
31:('M',sc(WARM,["room",dict(floor=980,seed=170)],[*WALLT,*isaac(700,1000,660,0.2),*cardl("MARCUS: APPOINTMENT AVAILABLE",250,300,440,120),lt("ILLUSTRATION: EXAMPLE CONSTRAINTS",150,40,GR)],10,0.1)),
32:('M',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.5),*lap(1000),lt("BUSY THIS MONTH",150,40,CC)],10,0.1)),
34:('M',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.5),*lap(1000),R(1300,330,1700,620,(236,230,214,255)),("text",dict(s="WEEKEND",x=1500,y=470,px=50,c=DARK))],-10,0.1)),
35:('M',sc(DUSK,OFC,[*isaac(900,1000,660,0.3),R(1200,400,1500,700,(190,196,200,255)),("text",dict(s="CLINIC",x=1350,y=550,px=40,c=DARK))],10,0.1)),
36:('S',TB([],pal=NIGHT,clk=(11,5),man=0.3)),
38:('M',TB([*lay(850,760,200,16,(236,230,214,255))],pal=NIGHT,clk=(11,6),elbow=True)),
40:('S',TB([],pal=NIGHT,clk=(11,7),man=0.4)),
41:('C',sc(CAFE,["wall",{}],[*cardp(560,380,1360,640,"ADDIS & MAHALIK, 2003",52),lt("AMERICAN PSYCHOLOGIST",150,44,GR)],10,0.07)),
44:('M',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.5),lt("WORK SCHEDULE: NO FREE SLOT",150,40,CC),*lap(1000)],-10,0.1)),
46:('M',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.5),*lap(1000),R(1250,320,1350,400,(236,230,214,255)),lt("DR APPT? LATER",150,40,CC)],10,0.1)),
48:('M',sc(WARM,["room",dict(floor=980,seed=192)],[R(500,820,1500,850,WOOD),*[R(520+k*250,850,544+k*250,980,WOOD) for k in range(4)],*isaac(700,1000,660,0.2),lt("UNPAID SHIFT",150,40,CC),R(0,0,1,1,(0,0,0,0)),R(0,0,1,1,(0,0,0,0))],10,0.1)),
51:('M',TB([],pal=NIGHT,clk=(11,20),man=0.9,extra=phone_on_table(950,760,"BOOK",""))),
52:('M',sc(WARM,["room",dict(floor=980,seed=193)],[*isaac(700,1000,660,0.2),("man",dict(x=1050,y=1000,h=620,lean=0.1,col=(40,44,52,255))),R(1300,640,1700,664,WOOD),*[R(1320+k*120,664,1340+k*120,860,WOOD) for k in range(3)],R(1360,610,1480,640,(60,66,82,255))],10,0.1)),
54:('M',sc(WARM,["room",dict(floor=980,seed=193)],[*isaac(700,1000,660,0.4),("man",dict(x=1050,y=1000,h=620,lean=-0.1,col=(40,44,52,255))),R(1300,640,1700,664,WOOD),R(1360,610,1480,640,(60,66,82,255))],-10,0.1)),
55:('M',sc(WARM,["room",dict(floor=980,seed=194)],[*isaac(700,1000,660,0.3),*wait_room()[:0],("woman",dict(x=1300,y=1000,h=640,lean=-0.2)),R(1500,300,1850,420,(120,100,70,255)),("text",dict(s="CLINIC",x=1675,y=360,px=34,c=PAPER))],10,0.1)),
57:('M',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.5),*lap(1000),R(1250,520,1450,700,(60,44,36,255))],-10,0.1)),
59:('C',sc(CAFE,["wall",{}],[*cardp(560,380,1360,640,"GALDAS, CHEATER & MARSHALL, 2005",44),lt("JOURNAL OF ADVANCED NURSING",150,44,GR)],-10,0.07)),
61:('M',sc(WARM,["room",dict(floor=980,seed=195)],[*isaac(700,1000,660,0.3),("man",dict(x=1050,y=1000,h=620,lean=0.1,col=(40,44,52,255))),lt("INDEPENDENT. STRONG.",150,40,CC),R(0,0,1,1,(0,0,0,0))],10,0.1)),
64:('S',TB([],clk=(11,30),man=0.4)),
66:('M',sc(CAFE,["room",dict(floor=980,seed=196)],[("woman",dict(x=500,y=1000,h=640,lean=0.3)),*isaac(1000,1000,660,-0.3),("woman",dict(x=1500,y=1000,h=600,lean=0.1)),R(1650,880,1850,900,WOOD)],10,0.1)),
70:('M',TB([],pal=NIGHT,clk=(11,40),man=0.5,extra=phone_on_table(950,760,"BOOK",""))),
71:('M',TB([R(900,744,1100,760,(236,230,214,255))],pal=NIGHT,clk=(11,41),man=0.7)),
73:('M',TB([*lay(850,760,260,3,(236,230,214,255)),*cardl("1. HOW LONG",800,560,300,80)],pal=NIGHT,clk=(11,42),man=0.8)),
76:('M',TB([*cardl("1. HOW LONG? 6 WEEKS",800,500,360,80),*cardl("2. WHAT CHANGED?",800,590,360,80)],pal=NIGHT,clk=(11,43),man=0.8)),
78:('M',TB([*cardl("1. HOW LONG? 6 WEEKS",800,430,360,80),*cardl("2. WHAT CHANGED? NOTHING",800,520,360,80),*cardl("3. WHAT AM I AFRAID OF?",800,610,360,80)],pal=NIGHT,clk=(11,44),man=0.8)),
81:('M',TB([*cardl("THEY'LL FIND SOMETHING",800,430,360,80),*cardl("...AND THEN I'LL KNOW",800,530,360,80)],pal=NIGHT,clk=(11,46),man=0.9)),
83:('M',TB([lt("SYMPTOM NOTES, MEDICATION LIST (OPTIONAL)",150,40,CC)],pal=NIGHT,clk=(11,48),man=0.6)),
85:('M',sc(WARM,KIT,[*isaac(900,1000,660,0.3),("woman",dict(x=1350,y=1000,h=620,lean=-0.3)),R(1000,830,1160,880,(120,90,70,255)),R(1040,820,1100,830,(236,230,214,255))],10,0.1)),
88:('M',sc(WARM,KIT,[*isaac(900,1000,660,0.1),("woman",dict(x=1350,y=1000,h=620,lean=-0.4)),R(1000,830,1160,880,(120,90,70,255)),R(1040,820,1100,830,(236,230,214,255)),R(1320,700,1380,760,(236,230,214,255))],-10,0.1)),
91:('M',sc(WARM,KIT,[*isaac(850,1000,660,0.1),("woman",dict(x=1300,y=1000,h=620,lean=-0.1)),R(1000,830,1160,880,(120,90,70,255))],10,0.1)),
93:('M',CL(0,f=1)),
94:('M',CL(0,f=2)),
95:('M',CL(1)),
97:('M',TB([],clk=(8,40),extra=[*phone_on_table(950,760,"CONFIRMED","THU 8:40"),("woman",dict(x=1700,y=1000,h=600,lean=-0.3))])),
99:('M',sc(WARM,KIT,[("woman",dict(x=1300,y=1000,h=620,lean=-0.3)),*isaac(800,1000,660,0.3),R(1500,700,1900,720,WOOD),R(1560,640,1660,700,(180,176,168,255)),R(1580,620,1640,640,(150,150,150,255))],-10,0.1)),
100:('S',sc(WARM,["room",dict(floor=980,seed=197)],[*isit(700,950,500,0.5),*chair(700),*wait_room()[:0]],10,0.1)),
102:('M',sc(WARM,["room",dict(floor=980,seed=198)],[*wait_room(),*isit(650,950,480,0.5),("man",dict(pose="sit",x=1150,y=950,h=480,lean=0.2,col=(50,54,66,255)))],10,0.1)),
103:('M',sc(WARM,["room",dict(floor=980,seed=198)],[*wait_room(),*isit(650,950,480,0.3),R(1100,780,1200,800,(150,60,60,255)),("woman",dict(pose="sit",x=1250,y=950,h=460,lean=-0.3))],-10,0.1)),
104:('M',sc(WARM,["room",dict(floor=980,seed=198)],[*wait_room(),*isit(650,950,480,0.3),("man",dict(pose="sit",x=1150,y=950,h=480,lean=0.5,col=(50,54,66,255))),R(1120,780,1240,800,(236,230,214,255))],10,0.1)),
107:('M',sc(WARM,["room",dict(floor=980,seed=198)],[*wait_room(),*isaac(900,1000,660,0.2),("woman",dict(x=1400,y=1000,h=620,lean=-0.3))],-10,0.1)),
108:('M',sc(WARM,["room",dict(floor=980,seed=171)],[*exam_bench(),*isit(780,830,480,0.3),("woman",dict(x=1450,y=1000,h=640,lean=-0.2)),R(1330,640,1420,730,PAPER),R(400,300,760,520,(190,196,200,255)),R(1400,260,1840,420,(120,100,70,255)),("text",dict(s="CHECK-UP ROOM",x=1620,y=340,px=30,c=PAPER))],10,0.1)),
110:('M',sc(WARM,["room",dict(floor=980,seed=171)],[*exam_bench(),*isit(780,830,480,0.3),("woman",dict(x=1450,y=1000,h=640,lean=-0.4)),R(1330,640,1420,730,PAPER),R(900,700,960,780,(236,230,214,255))],-10,0.1)),
111:('M',sc(WARM,["room",dict(floor=980,seed=171)],[*exam_bench(),*isit(780,830,480,0.1),("woman",dict(x=1450,y=1000,h=640,lean=-0.2)),R(1330,640,1420,730,PAPER),R(400,300,760,520,(190,196,200,255))],10,0.1)),
112:('S',sc(WARM,["room",dict(floor=980,seed=171)],[*exam_bench(),*isit(780,830,480,0.5),("woman",dict(x=1450,y=1000,h=640,lean=0.1)),R(1330,640,1420,730,PAPER)],-10,0.1)),
114:('M',sc(WARM,["room",dict(floor=980,seed=171)],[*exam_bench(),*isit(780,830,480,0.3),("woman",dict(x=1450,y=1000,h=640,lean=-0.2)),R(1330,640,1420,730,PAPER),lt("NEXT STEPS + A DATE",150,40,CC)],10,0.1)),
117:('M',sc(DUSK,["room",dict(floor=980,seed=199)],[*car_int(),*isit(800,950,480,0.1)][:0]+[R(300,700,1700,980,(34,38,48,255)),*isit(800,950,480,0.1),R(1000,740,1100,760,(236,230,214,255)),R(1250,380,1700,620,(120,150,180,255))],10,0.1)),
118:('M',sc(DUSK,["room",dict(floor=980,seed=199)],[R(300,700,1700,980,(34,38,48,255)),*isit(800,950,480,0.3),R(1000,740,1100,760,(236,230,214,255)),R(1250,380,1700,620,(120,150,180,255)),*phone_on_table(1400,700,"",0)[:0]],-10,0.1)),
122:('M',sc(DUSK,["room",dict(floor=980,seed=199)],[R(300,700,1700,980,(34,38,48,255)),*isit(800,950,480,0.8),R(1250,380,1700,620,(120,150,180,255)),("phone",dict(x=1000,y=760,w=130,lines=("WENT. PLAN FOR","NEXT STEPS")))],10,0.1)),
124:('C',sc(NIGHT,["wall",{}],[*cardp(380,250,1620,520,"GENERAL INFORMATION, NOT A DIAGNOSIS",54),*cardp(380,560,1620,760,"COUGH OVER 3 WEEKS: CONTACT A HEALTHCARE PROFESSIONAL",44)],10,0.07)),
126:('C',sc(NIGHT,["wall",{}],[*cardp(380,230,1620,430,"URGENT HELP: SEVERE OR WORSENING COUGH, VERY UNWELL,",40),*cardp(380,450,1620,640,"CHEST PAIN, COUGHING UP BLOOD, DIFFICULTY BREATHING",44),lt("CALL YOUR LOCAL EMERGENCY NUMBER FOR SEVERE SYMPTOMS",720,36,CC)],-10,0.07)),
129:('M',TB([lt("HOW LONG",150,40,CC),R(0,0,1,1,(0,0,0,0)),R(0,0,1,1,(0,0,0,0))],clk=(8,30),man=0.7)),
134:('M',TB([lt("CONTACT A CLINICIAN NOW",150,40,CC),*phone_on_table(1300,760,"CALL","")],clk=(8,31),man=0.7)),
136:('M',sc(WARM,KIT,[*isaac(900,1000,660,0.3),("woman",dict(x=1350,y=1000,h=620,lean=-0.3)),R(1000,830,1160,880,(120,90,70,255))],10,0.1)),
138:('M',sc(DUSK,["room",dict(floor=980,seed=172)],[R(0,900,2000,980,(70,52,44,255)),R(300,640,1800,664,WOOD),*[R(300+k*250,664,324+k*250,900,WOOD) for k in range(7)],*chair(800,950),*isit(800,950,480,0.5),("woman",dict(x=1250,y=900,h=600,lean=-0.2)),R(1500,610,1640,640,PAPER),lt("FICTIONAL STORY",150,44,GR)],10,0.1)),
142:('M',sc(DUSK,["room",dict(floor=980,seed=172)],[R(0,900,2000,980,(70,52,44,255)),R(300,640,1800,664,WOOD),*[R(300+k*250,664,324+k*250,900,WOOD) for k in range(7)],*chair(800,950),*isit(800,950,480,0.1),("woman",dict(x=1250,y=900,h=600,lean=-0.4)),R(1500,610,1640,640,PAPER)],-10,0.1)),
144:('C',sc(NIGHT,["wall",{}],[("text",dict(s="GROUNDED MAN",x=1000,y=450,px=130,c=CG)),("text",dict(s="UNDERSTAND YOURSELF. UNDERSTAND OTHERS.",x=1000,y=620,px=46,c=CC))],10,0.0)),
}
SCENES=[(k,E[k][1]) for k in sorted(E)]
CATS={k:E[k][0] for k in E}
