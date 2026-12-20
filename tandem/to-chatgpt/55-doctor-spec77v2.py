import importlib.util,sys,json
sys.path.insert(0,'/mnt/project-files/youtube/dark-src3')
def _ld(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
_b=_ld('m77base','/mnt/project-files/youtube/dark-src3/specs/77.py')
globals().update({k:v for k,v in _b.__dict__.items() if not k.startswith('_') and k not in ('SCENES','CATS')})
_TL=json.load(open('/mnt/project-files/youtube/dark/77-why-men-put-off-seeing-a-doctor/timeline.json'))['timeline']
E2=dict(_b.E)
LED={}   # key -> reason
def put(k,cat,scene,why): E2[k]=(cat,scene); LED[k]=why
def drop(*ks):
    for k in ks: E2.pop(k,None)
SK=(150,110,90,255);PEN=(30,30,120,255)
# ---------- parked car ----------
def carscene(man=0.3,phone=None,slip=None,note=None,eng=False,seed=210,x=800):
    o=[R(0,300,2000,700,(70,92,110,255)),R(1200,380,1800,700,(120,100,86,255))]
    for k in range(4): o+=[R(1260+k*130,420,1330+k*130,500,(190,196,200,255))]
    o+=[R(1200,700,1800,720,(60,60,66,255))]
    o+=[R(1250+k*150,720,1256+k*150,780,PAPER) for k in range(4)]
    o+=[R(0,700,2000,980,(34,38,48,255)),R(0,280,140,720,(24,26,32,255)),R(1860,280,2000,720,(24,26,32,255)),R(0,280,2000,320,(24,26,32,255))]
    o+=[("disc",dict(x=560,y=800,r=150,c=(20,22,26,255))),("disc",dict(x=560,y=800,r=110,c=(34,38,48,255))),R(420,790,700,812,(20,22,26,255))]
    o+=[*isit(x,950,480,man)]
    o+=[R(x+70,650,x+84,780,(190,60,50,255)),R(x+52,780,x+104,830,(236,230,214,255))]   # lanyard + badge
    if slip: o+=[R(1250,860,1500,900,(70,50,44,255)),R(1290,830,1460,866,PAPER),("text",dict(s="FOLLOW-UP VISIT",x=1375,y=848,px=22,c=DARK))]
    if phone: o+=[("phone",dict(x=1100,y=800,w=170,lines=phone))]
    if note: o+=[lt(note,150,40,CC)]
    return o
def car(**kw): return sc(DUSK,["room",dict(floor=980,seed=kw.pop('seed',210))],carscene(**kw),kw.pop('pan',10) if False else 10,0.1)
def carp(pan=10,**kw): return sc(DUSK,["room",dict(floor=980,seed=210)],carscene(**kw),pan,0.1)
# S04 parked car (110-142)
put(32,'M',carp(man=0.1,note="PARKED OUTSIDE WORK, ENGINE OFF"),"parked car, lanyard, engine off; scene change from table to car")
put(34,'M',carp(man=0.3,phone=("ELENA:","HOW'S THE COUGH?"),pan=-10),"phone lights with Elena's message on dash; Marcus looks at it")
put(35,'M',carp(man=0.6,phone=("ELENA:","HOW'S THE COUGH?","..."),pan=10),"Marcus leans toward phone; typing dots; hesitation")
put(36,'M',carp(man=0.9,phone=("BETTER ON","WEEKENDS"),pan=-10),"his typed reply shown; head lowers")
put(38,'S',carp(man=0.4,phone=("",""),pan=10),"phone dark; Marcus sits in car looking out (mostly static)")
put(40,'S',carp(man=0.2,note="NOT PROOF HE'S HEALTHY",pan=-10),"static car beat with text")
# ---------- S05 / S08 research cards, shortened, with context ----------
def desk_phone(txt,man=0.5,pan=10):
    return sc(WARM,OFC,[*desk(),*isit(800,950,480,man),("phone",dict(x=1150,y=600,w=150,lines=txt)),R(1300,330,1700,620,(236,230,214,255)),("text",dict(s="THIS WEEK",x=1500,y=380,px=36,c=DARK)),*[R(1330,420+k*50,1670,440+k*50,(200,194,180,255)) for k in range(3)]],pan,0.1)
put(41,'M',desk_phone(("REMINDER:","CHECK-UP?"),0.3),"phone reminder lit on desk; man glances (short)")
put(42,'C',_b.E[41][1],"source card, bright, 8.9 s (146.6-155.5)")
E2[41]=E2[41]
put(155.5,'M',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.8),("phone",dict(x=1150,y=600,w=150,lines=("REMINDER:","CHECK-UP?"))),lt("A PROPOSED FRAMEWORK",150,44,CC)],-10,0.1),"back to desk with reminder; man turns away from it")
put(43,'M',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.2),R(1050,560,1250,740,(236,230,214,255)),lt("NOT A NEW EXPERIMENT",150,44,CC)],10,0.1),"he holds a printed page; framework not experiment")
drop(44,46,48,51)   # re-add below with originals
for k in (44,46,48,51): E2[k]=_b.E[k]; LED[k]="original scene kept"
def stackp(x,y): return [R(x,y-20,x+260,y,(236,230,214,255)),R(x+10,y-40,x+250,y-20,(222,216,200,255)),R(x+20,y-60,x+240,y-40,(236,230,214,255))]
put(59,'C',_b.E[59][1],"source card, bright, 9.0 s (233.0-242.0)")
put(242.0,'M',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.5),*stackp(1000,740),*stackp(1280,740),("text",dict(s="STUDIES ON MEN AND HELP-SEEKING",x=1100,y=560,px=36,c=PAPER))],10,0.1),"desk with two stacks of studies; reader turns pages")
# ---------- S10 notebook close-up ----------
def nb(lines,pen_y,man=0.7,pan=10,note=None):
    o=[R(0,0,2000,1000,(26,22,24,255)),R(520,120,1480,780,(236,230,214,255)),R(500,100,520,800,(90,60,50,255))]
    for k in range(9): o+=[R(560,200+k*64,1440,203+k*64,(200,200,190,255))]
    for i,s in enumerate(lines): o+=[("text",dict(s=s,x=1000,y=190+i*100,px=44,c=PEN))]
    if pen_y is not None:
        o+=[R(1000,pen_y,1230,pen_y+10,(20,20,90,255)),R(1230,pen_y-8,1420,pen_y+30,SK),R(1380,pen_y-20,1700,pen_y+60,SK)]
    if note: o+=[lt(note,860,38,CC)]
    return sc(NIGHT,["wall",{}],o,pan,0.06)
NL=["1. HOW LONG? SIX WEEKS","2. WHAT CHANGED? STILL THERE","3. AFRAID THEY'LL FIND SOMETHING"]
put(71,'M',TB([R(900,744,1100,760,(236,230,214,255)),R(1000,730,1090,740,(20,20,90,255))],pal=NIGHT,clk=(11,41),man=0.7),"man takes clean sheet and pen at the table")
put(73,'M',nb([NL[0]],225,note="CLOSE-UP"),"pen writes line 1: SIX WEEKS")
put(76,'M',nb([NL[0],NL[1]],325),"line 2 appears: STILL THERE; pen lower")
put(78,'M',nb(NL,425),"line 3 appears: AFRAID THEY'LL FIND SOMETHING")
put(81,'M',nb(NL+["...AND THEN I'LL KNOW"],525,pan=-10),"4th line appears; pen lower")
put(83,'M',nb(NL+["...AND THEN I'LL KNOW","+ SYMPTOM NOTES, MEDICATIONS"],625,pan=10),"note about notes & medications added")
# ---------- S11 couch handoff ----------
def couch(x0=350,x1=1250): return [R(x0,690,x1,890,(86,60,56,255)),R(x0-40,760,x0+30,930,(70,48,44,255)),R(x1-30,760,x1+40,930,(70,48,44,255)),R(x0,880,x1,935,(110,78,70,255)),R(x0+20,935,x0+50,980,WOOD),R(x1-50,935,x1-20,980,WOOD)]
def cs(mx,wx,paper,man=0.3,wl=-0.3,note=None):
    o=[*couch(),*isit(mx,950,480,man),("woman",dict(x=wx,y=1000,h=620,lean=wl)),*paper]
    if note: o.append(lt(note,150,40,CC))
    return sc(WARM,KIT,o,10,0.1)
put(85,'M',cs(600,1150,[R(820,780,920,850,PAPER)],0.1,-0.3),"man holds the paper out toward Elena on a couch")
put(88,'M',cs(600,1000,[R(900,700,970,770,PAPER),R(905,712,965,716,(120,120,130,255)),R(905,732,965,736,(120,120,130,255))],0.6,-0.4),"paper now in Elena's hands; she reads; she has moved closer")
put(91,'M',cs(650,860,[R(780,690,840,760,PAPER)],0.4,-0.1,"SHE OFFERS TO SIT WITH HIM"),"Elena moves right next to him on the couch")
# ---------- S13 waiting room ----------
def rack(): return [R(1560,460,1760,900,(110,80,60,255)),*[R(1580+(k%3)*58,500+(k//3)*90,1620+(k%3)*58,570+(k//3)*90,((200,90,70,255),(90,150,190,255),(220,190,90,255))[k%3]) for k in range(9)]]
def wr(extra,seed=198,pan=10): return sc(WARM,["room",dict(floor=980,seed=seed)],[*wait_room(),*rack(),*extra],pan,0.1)
put(102,'M',wr([*isit(650,950,480,0.5)]),"waiting room with clock, magazine rack, Marcus seated")
put(103,'M',wr([*isit(650,950,480,0.3),("woman",dict(pose="sit",x=1150,y=950,h=460,lean=-0.3)),R(1120,780,1230,810,(150,60,60,255))],pan=-10),"woman seated reading a magazine")
put(104,'M',wr([*isit(650,950,480,0.3),("man",dict(pose="sit",x=1150,y=950,h=480,lean=0.5,col=(50,54,66,255))),R(1120,780,1240,800,(236,230,214,255)),R(1200,775,1230,782,(20,20,90,255))],pan=10),"older man does a crossword at the next seat")
put(107,'M',wr([*isaac(1350,1000,660,0.1),R(1450,640,1500,700,(220,190,90,255))],pan=-10),"Marcus stands at the rack and takes a magazine")
put(426.5,'M',wr([("door",dict(x=300,y=980,h=640,w=300,open=0.8,light=True)),("woman",dict(x=520,y=1000,h=620,lean=0.3,col=(70,150,150,255))),*isaac(1250,1000,660,0.3),lt("NURSE: MARCUS?",150,44,CC)],pan=10),"nurse calls him at the door; he turns toward her")
# ---------- S15 car after clinic ----------
put(117,'M',carp(man=0.1,note="IN THE CAR AFTER THE VISIT",pan=10),"Marcus sits in parked car before starting engine")
put(118,'M',carp(man=0.3,slip=True,note="FOLLOW-UP SLIP ON THE SEAT",pan=-10),"follow-up slip on passenger seat; he looks over at it")
def insert(lines): return sc(GREYP,["wall",{}],[*phone_in(1000,560,320,lines),lt("MARCUS TO ELENA",150,44,CG)],10,0.07)
put(122,'M',carp(man=0.8,phone=("WENT.","PLAN SET"),pan=10),"he texts Elena from the parked car; phone lit")
put(489.0,'M',insert(("WENT. PLAN FOR","NEXT STEPS","WILL TELL YOU EVERYTHING")),"text insert: message to Elena, readable")
# ---------- S16 safety ----------
put(126,'C',sc(NIGHT,["wall",{}],[*cardp(380,230,1620,430,"URGENT HELP: SEVERE OR WORSENING COUGH, VERY UNWELL,",40),*cardp(380,450,1620,640,"CHEST PAIN, COUGHING UP BLOOD, DIFFICULTY BREATHING",44)],-10,0.07),"safety list card (exempt; no motion quota)")
put(127,'C',sc(NIGHT,["wall",{}],[*cardp(300,200,1700,380,"SEVERE BREATHING DIFFICULTY",60),*cardp(300,410,1700,590,"POSSIBLE HEART ATTACK OR STROKE",60),*cardp(300,620,1700,790,"CALL LOCAL EMERGENCY NUMBER NOW",56)],10,0.07),"approved emergency sentence as large card (exempt)")
put(128,'C',sc(NIGHT,["wall",{}],[*cardp(380,330,1620,560,"YOU DON'T NEED TO KNOW THE CAUSE BEFORE ASKING FOR HELP",44)],-10,0.07),"approved sentence as card (exempt)")
CATS={}
_items=[]
for k in E2:
    st=k if isinstance(k,float) else _TL[k][2]
    _items.append((st,k))
_items.sort()
SCENES=[(k,E2[k][1]) for _,k in _items]
CATS={k:E2[k][0] for k in E2}
