import importlib.util,sys,json
sys.path.insert(0,'/mnt/project-files/youtube/dark-src3')
def _ld(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
_a=_ld('m77v2x','/mnt/project-files/youtube/dark-src3/specs/77v2.py')
_b=_ld('m78p2','/mnt/project-files/youtube/dark-src3/specs/78proof2.py')
g={k:v for k,v in _a.__dict__.items() if not k.startswith('_')};g.update({k:v for k,v in _b.__dict__.items() if not k.startswith('_')})
globals().update({k:v for k,v in g.items() if k not in('SCENES','CATS','E','E2','LED','STILLS','ANIM','put','drop')})
D='/mnt/project-files/youtube/dark/78-when-becoming-a-dad-makes-you-lose-yourself'
_TL=json.load(open(D+'/timeline.json'))['timeline']
E={};LED={}
def put(k,cat,scene,why): E[k]=(cat,scene); LED[k]=why
BAG=(50,60,90,255)
def gcase(x,y):  # closed guitar case: wide lower body, narrow neck part, latches, handle
    return [R(x,y+170,x+170,y+400,(60,44,36,255)),R(x+45,y,x+125,y+185,(60,44,36,255)),R(x+10,y+250,x+160,y+262,(150,130,90,255)),R(x+20,y+300,x+42,y+322,(190,170,110,255)),R(x+128,y+300,x+150,y+322,(190,170,110,255)),R(x+60,y-14,x+110,y+4,(40,30,26,255))]
def tag(s,y=150,c=None): return lt(s,y,44,c or GR)
def kit(extra,pal=NIGHT,pan=10,seed=0): return sc(pal,KIT,extra,pan,0.1)
def room(extra,pal=WARM,seed=300,pan=10): return sc(pal,["room",dict(floor=980,seed=seed)],extra,pan,0.1)
def msg(lines,who="SAM"): return sc(GREYP,["wall",{}],[*phone_in(1000,560,330,lines),lt(who,150,44,CG)],10,0.07)
# ---- S1
put(0,'S',kit([*table(300,900,760),R(560,690,610,760,(236,230,214,255)),R(572,660,598,690,(200,170,120,255)),*jstand(1100,660,0.3),*gcase(1500,560),tag("3:12 A.M. · FICTIONAL STORY")]),"kitchen, bottle warming; static establishing")
put(1,'S',room([*nursery(),tag("UPSTAIRS: HIS DAUGHTER, ASLEEP ON HER BACK")],WARM,183),"upstairs cutaway, flat crib, nothing in it")
put(2,'S',room([R(300,820,1300,880,(86,60,56,255)),R(300,880,1300,980,(60,46,44,255)),R(420,780,1100,830,(236,230,214,255)),("disc",dict(x=1130,y=800,r=34,c=(60,50,46,255))),tag("HIS WIFE IS ASLEEP")],NIGHT,184),"bed with sleeping figure; static")
put(4,'M',kit([*table(300,900,760),*jstand(1000,660,0.5),*gcase(1450,560),tag("A GUITAR CASE HE HASN'T OPENED SINCE SPRING")]),"Daniel turns toward the case in the corner")
put(5,'S',kit([*table(300,900,760),*jstand(1000,660,0.2),*gcase(1450,560),lt("DANIEL IS 34 · FICTIONAL STORY",150,44,GR)],pan=-10),"label beat, static")
put(7,'M',kit([*jstand(1150,660,0.6),*gcase(1450,560),R(1350,700,1420,760,SK),tag("HE LOVES HIS LIFE. HE ALSO MISSES HIMSELF.")],pan=10),"he walks to the case and rests a hand on it")
# ---- S2
def cal(x=300,y=220): return form(x,y,420,330,"BABY CHECK-UP",4)
put(8,'M',kit([*table(300,1700,760),*cal(),*isit(800,950,480,0.2),tag("NINE MONTHS AGO: DAYS WITH EDGES")],WARM),"table montage start: calendar with appointment")
put(10,'M',room([("woman",dict(x=1350,y=1000,h=620,lean=-0.4)),*cradle(1290,700),*isaac(850,1000,660,0.3),R(1000,820,1100,880,(236,230,214,255)),tag("NOW THE BABY IS IN THE MIDDLE")],WARM,301),"Priya hands him the baby and a list")
put(11,'M',kit([*table(300,1700,760),*isit(800,950,480,0.8),R(1000,640,1250,740,(60,66,82,255)),R(1010,650,1240,730,(150,170,190,255)),R(1350,700,1500,760,PAPER),tag("WORKING LONGER FOR THE NUMBERS")],WARM,pan=-10),"laptop and bills; he leans into the laptop")
put(12,'M',room([*isaac(1000,1000,660,0.2),*cradle(940,700),R(1250,830,1350,880,(236,230,214,255)),tag("THE EVENING SHIFT AT HOME")],NIGHT,302),"he carries the baby and a bottle on the evening shift")
put(14,'S',room([*form(500,300,700,420,"THIS WEEK",4),*jstand(1400,660,0.3),tag("HIS NAME NO LONGER A LINE ON THE CALENDAR")],WARM,303),"calendar with no line for him; static")
# ---- S3 phone
put(15,'M',msg(("SAM:","ARE YOU COMING","THURSDAY?")),"incoming text on a medium phone insert")
put(17,'M',msg(("YOU:","maybe next month|"),"DANIEL"),"he types, then deletes")
put(18,'M',msg(("YOU:","I'll try|"),"DANIEL"),"second draft typed")
put(19,'M',room([R(900,760,1100,800,(40,44,52,255)),("disc",dict(x=1000,y=780,r=14,c=(120,200,120,255))),*jstand(500,660,0.4),("phone",dict(x=1400,y=700,w=140,lines=("",""))),tag("THE MONITOR CRACKLES")],NIGHT,304),"monitor lights up beside the phone")
put(20,'M',msg(("YOU:","CAN'T MAKE IT","THIS WEEK"),"DANIEL"),"final message sent")
put(23,'M',room([*jstand(500,660,0.3),("woman",dict(x=1500,y=1000,h=620,lean=-0.3)),*cradle(1440,700),("clock",dict(x=1000,y=300,r=110,hh=7,mm=0)),tag("PRIYA ALONE FOR TWO HOURS")],WARM,305),"imagined Thursday: Priya alone with the baby, clock")
# ---- S4 bed
def bed(phones=0,mon=True,l=0.4,r=0.5):
    o=[R(250,820,1750,880,(86,60,56,255)),R(250,880,1750,980,(60,46,44,255)),R(250,560,290,880,(70,48,44,255)),*isit(600,880,480,l),("man",dict(pose="sit",x=1400,y=880,h=460,lean=-r,col=(70,60,66,255)))]
    if mon: o+=[R(940,780,1010,830,(40,44,52,255)),("disc",dict(x=975,y=800,r=12,c=(120,200,120,255)))]
    if phones: o+=[R(780,700,830,740,(150,170,200,255)),R(1150,700,1200,740,(150,170,200,255))]
    return o
put(26,'M',room(bed(0,True,0.4,0.5),NIGHT,306),"two figures on the bed, backs slightly turned, monitor glowing")
put(29,'M',room([*bed(1,True,0.8,0.8),tag("NO REAL CONVERSATION IN WEEKS")],NIGHT,306,-10),"both on phones; heads dip")
put(31,'S',room([*bed(0,True,0.2,0.2),lt("BOTH STRUGGLING TO FIND TIME FOR THEMSELVES",150,40,CC)],NIGHT,306),"static bed beat")
# ---- S5 office
def office(h,m,face=True,lean=0.5,extra=()):
    return sc(NIGHT,OFC,[*desk(),*isit(800,950,480,lean),R(1000,610,1250,740,(60,66,82,255)),R(1010,620,1240,730,(150,170,190,255)),R(1300,700,1400,740,(40,40,44,255)),("clock",dict(x=1500,y=330,r=105,hh=h,mm=m)),*extra],10,0.1)
put(32,'M',office(7,40),"office after hours, clock 7:40, phone face down")
put(35,'M',office(8,0,lean=0.9),"clock moves to 8:00; he leans back")
put(36,'M',office(8,20,lean=0.2,extra=[tag("RELIEF, THEN GUILT")]),"clock 8:20; he sits up")
put(38,'M',room([("woman",dict(x=1300,y=1000,h=620,lean=-0.3)),*cradle(1240,700),*[R(900,780,1100,800,(120,90,70,255))],tag("PRIYA IS STILL DOING THE WORK THERE")],NIGHT,307),"cut home: Priya with the baby")
# ---- S6 research card
put(40,'M',room([*isaac(900,1000,660,0.3),("woman",dict(x=1400,y=1000,h=620,lean=-0.3)),*cradle(1340,700),tag("A LOOK AT THE RESEARCH")],WARM,308),"short family swap beat before card")
put(41,'C',sc(CAFE,["wall",{}],[*cardp(380,380,1620,640,"PAULSON & BAZEMORE, 2010",50),lt("JAMA",150,50,GR)],10,0.07),"source card ~9 s (173.2-182.5)")
put(42,'M',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.5),*stackp(1000,740),*stackp(1280,740),*stackp(1560,740),tag("43 STUDIES, POOLED")],-10,0.1),"he leafs through stacks of studies; no data shown")
put(43,'S',sc(WARM,OFC,[*desk(),*isit(800,950,480,0.2),lt("A 2010 REVIEW, NOT A CURRENT ESTIMATE",150,40,CC)],10,0.1),"static desk")
# ---- S7
put(45,'S',room([R(300,520,1700,545,WOOD),*[R(520+k*320,545,544+k*320,640,WOOD) for k in range(2)],R(620,330,820,520,(236,230,214,255)),("clock",dict(x=1000,y=430,r=90,hh=3,mm=15)),R(1250,330,1400,520,PAPER),("text",dict(s="ILLUSTRATION",x=1000,y=700,px=40,c=PAPER))],WARM,309),"illustrative shelf objects; static")
put(46,'M',sc(CAFE,["wall",{}],[*[("man",dict(x=300+k*170,y=1000,h=420,col=(30,32,40,255))) for k in range(8)],tag("NUMBERS ARE ABOUT GROUPS")],10,0.1),"crowd of small figures; groups")
put(48,'M',room([R(500,300,1500,820,(70,60,56,255)),R(560,360,760,520,(235,200,120,255)),R(1240,360,1440,520,(235,200,120,255)),("man",dict(x=660,y=820,h=240,col=(30,30,36,255))),tag("IT CAN'T TELL YOU WHAT'S HAPPENING IN YOUR HOUSE")],NIGHT,310),"one house with two lit windows and one figure inside")
put(49,'S',room([*isaac(700,1000,660,0.2),("woman",dict(x=1300,y=1000,h=620,lean=-0.2)),R(900,300,1100,340,(236,230,214,255)),lt("BOTH DESERVE SUPPORT",150,48,CC)],WARM,311),"two figures side by side; static")
# ---- S8 park
def park(dx,pl,lean=0.2,note=None,ball=1300,door=False):
    o=[R(0,700,2000,930,(70,86,60,255)),R(0,930,2000,980,(176,160,130,255)),R(1000,860,1900,880,(90,120,70,255)),*goal(1650),("disc",dict(x=ball,y=900,r=14,c=(236,230,214,255))),*[q for p_ in pl for q in player(*p_)]]
    o+=[*jstand(dx,640,lean),R(dx+190,860,dx+340,925,(60,66,82,255)),R(dx+210,800,dx+320,860,(70,76,92,255)),L(((dx+210,830),(dx+120,790),(dx+100,800)),10,DARK),L(((dx+30,520),(dx+100,650),(dx+100,798)),14,DARK),("disc",dict(x=dx+222,y=952,r=26,c=DARK)),("disc",dict(x=dx+320,y=952,r=26,c=DARK))]
    if note: o.append(lt(note,150,38,GR))
    return sc(CAFE,["room",dict(floor=980,seed=181)],o,-10,0.1)
put(52,'M',park(250,[(1100,0),(1220,1),(1450,-1)],0.2,"SATURDAY: STROLLER STAYS WITH HIM, ON THE PATH"),"Daniel walks the stroller along the path")
put(54,'M',park(520,[(1150,1),(1300,-1),(1480,0)],0.3,None,1350),"he moves on; players pass the ball")
put(55,'M',park(760,[(1180,0),(1330,1),(1500,-1)],0.6,"HE SLOWS DOWN AND WATCHES",1420),"stops; leans toward the game")
put(59,'M',park(760,[(1180,1),(1330,0),(1500,0)],0.1,"THE BABY MAKES A SMALL NOISE",1280),"turns back; adjusts blanket")
put(61,'M',room([("door",dict(x=1000,y=980,h=640,w=300,open=0.25,light=True)),*jstand(450,660,0.3),tag("LIKE WATCHING A DOOR CLOSE")],DUSK,312),"door nearly closed; he watches")
# ---- S9 Priya
def couch2(): return [R(350,690,1250,890,(86,60,56,255)),R(310,760,380,930,(70,48,44,255)),R(1220,760,1290,930,(70,48,44,255)),R(350,880,1250,935,(110,78,70,255))]
def jacket(): return [R(1500,500,1510,640,WOOD),R(1470,540,1540,700,(70,66,60,255))]
put(62,'M',room([*couch2(),("man",dict(pose="sit",x=700,y=950,h=460,lean=-0.3,col=(60,50,56,255))),R(820,820,900,850,(190,170,150,255)),R(1000,860,1060,910,(236,230,214,255)),*jacket(),R(1500,300,1850,620,(150,160,170,255)),tag("PRIYA, MIDDAY")],DUSK,313),"Priya on the couch with the baby, mug, grey window, his jacket on the hook")
put(64,'M',msg(("GROUP CHAT:","ANYONE UP","FOR COFFEE?"),"PRIYA"),"group chat she isn't answering")
put(65,'M',room([*couch2(),("man",dict(pose="sit",x=700,y=950,h=460,lean=0.6,col=(60,50,56,255))),R(1500,300,1850,620,(150,160,170,255)),tag("SHE MISSES THE PERSON SHE WAS")],DUSK,313,-10),"she turns to the window")
put(67,'S',room([*isaac(600,1000,660,0.3),("woman",dict(x=1500,y=1000,h=620,lean=-0.3)),lt("NEITHER HAS SAID IT",150,48,CC)],NIGHT,314),"two figures far apart; static")
# ---- S10
put(69,'C',sc(CAFE,["wall",{}],[*cardp(320,380,1680,640,"AMERICAN ACADEMY OF PEDIATRICS CLINICAL REPORT",42),lt("PEDIATRICS",150,50,GR)],-10,0.07),"source card ~8.7 s (294.8-303.5)")
put(303.5,'M',room([("woman",dict(x=1300,y=1000,h=620,lean=-0.3)),*cradle(1240,700),("woman",dict(x=500,y=1000,h=640,lean=0.2,col=(70,150,150,255))),R(820,830,980,860,WOOD),R(1030,830,1190,860,WOOD),tag("CLINIC: A SECOND CHAIR FOR THE OTHER PARENT")],WARM,315),"clinician and parent with baby, second chair")
put(70,'M',room([("woman",dict(x=500,y=1000,h=640,lean=0.2,col=(70,150,150,255))),*isaac(1200,1000,660,0.1),R(820,830,980,860,WOOD),tag("FATHERS' HEALTH IS FAMILY HEALTH")],WARM,315,-10),"father joins the second chair")
put(72,'S',room([*isaac(700,1000,660,0.2),("woman",dict(x=1300,y=1000,h=620,lean=-0.2)),lt("SUPPORT THAT FITS THEIR CIRCUMSTANCES",150,42,CC)],WARM,316),"static two figures")
# ---- S11
put(73,'M',kit([*gcase(1450,560),*jstand(1100,660,0.5),tag("DARK KITCHEN, AGAIN")]),"Daniel stands by the case in the dark")
put(74,'M',kit([*gcase(1450,560),*jstand(1100,660,0.5),("door",dict(x=500,y=980,h=640,w=300,open=0.8,light=True)),("woman",dict(x=520,y=1000,h=620,lean=0.3)),R(580,700,620,740,(236,230,214,255))]),"Priya appears in the doorway with a mug")
put(76,'M',kit([*gcase(1500,560),("man",dict(pose="sit",x=1000,y=950,h=480,lean=0.5)),("woman",dict(x=1250,y=1000,h=620,lean=-0.4)),R(1100,780,1160,830,(236,230,214,255))]),"she comes in; he starts to say it's nothing")
put(77,'M',kit([*gcase(1500,560),*isit(1000,950,480,0.9),("man",dict(pose="sit",x=1300,y=950,h=460,lean=-0.6,col=(70,60,66,255))),lt("I MISS ME.",150,60,CC)]),"both seated side by side; he lowers his head")
put(80,'M',kit([*gcase(1500,560),*isit(1000,950,480,0.2),("man",dict(pose="sit",x=1300,y=950,h=460,lean=-0.2,col=(70,60,66,255))),lt("I MISS ME TOO.",150,60,CC)]),"they turn toward each other")
# ---- S12 notepad close-up
def pad(L1,L2,pen):
    o=[R(0,0,2000,1000,(26,22,24,255)),R(300,120,1700,780,(236,230,214,255)),R(990,140,1010,780,(180,176,168,255))]
    o+=[("text",dict(s="DANIEL",x=650,y=190,px=48,c=PEN)),("text",dict(s="PRIYA",x=1350,y=190,px=48,c=PEN))]
    for i,s in enumerate(L1): o+=[("text",dict(s=s,x=650,y=300+i*100,px=40,c=PEN))]
    for i,s in enumerate(L2): o+=[("text",dict(s=s,x=1350,y=300+i*100,px=40,c=PEN))]
    if pen: o+=[R(pen[0],pen[1],pen[0]+210,pen[1]+10,(20,20,90,255)),R(pen[0]+210,pen[1]-8,pen[0]+400,pen[1]+30,SK),R(pen[0]+360,pen[1]-20,pen[0]+700,pen[1]+60,SK)]
    return sc(NIGHT,["wall",{}],o,10,0.06)
put(81,'M',room([R(500,740,1500,764,WOOD),R(520,764,544,980,WOOD),R(1456,764,1480,980,WOOD),*isit(700,950,480,0.3),("man",dict(pose="sit",x=1300,y=950,h=460,lean=-0.4,col=(70,60,66,255))),R(850,700,900,740,(236,230,214,255)),R(1050,700,1100,740,(236,230,214,255)),R(930,730,1030,744,PAPER),tag("TWO CUPS, A NOTEPAD")],NIGHT,317),"two cups and a notepad between them")
put(83,'M',pad([],[],(430,260)),"notepad close-up; two columns, pen ready")
put(84,'M',pad(["THURSDAY GAME","GUITAR"],[],(560,360)),"his column fills: THURSDAY GAME, GUITAR")
put(85,'M',pad(["THURSDAY GAME","GUITAR"],["SATURDAY RUN","BOOK CLUB"],(1260,360)),"her column fills: SATURDAY RUN, BOOK CLUB")
put(86,'S',pad(["THURSDAY GAME","GUITAR"],["SATURDAY RUN","BOOK CLUB"],None),"both finished lists, steady close-up")
# ---- S13 fridge
def fridge(circ):
    o=[R(500,200,1100,960,(190,196,200,255)),R(520,230,1080,330,(170,176,180,255)),R(1100,200,1110,960,(120,124,130,255)),*form(1250,300,520,380,"THIS WEEK",4)]
    if circ>=1: o+=[("disc",dict(x=1380,y=470,r=0,c=(200,90,70,255))),R(1300,440,1480,500,(200,90,70,255)),("text",dict(s="DANIEL THU",x=1380,y=470,px=24,c=PAPER))]
    if circ>=2: o+=[R(1540,540,1740,600,(90,130,170,255)),("text",dict(s="PRIYA SAT",x=1640,y=570,px=24,c=PAPER))]
    return o
put(89,'M',room([*fridge(0),*jstand(300,660,0.3),tag("THE SCHEDULE, TOGETHER")],WARM,318),"fridge calendar; they look at it")
put(90,'M',room([*fridge(1),*jstand(300,660,0.7),tag("DANIEL'S HOUR: THURSDAY")],WARM,318),"Thursday block appears (circled in red)")
put(91,'M',room([*fridge(2),*jstand(300,660,0.4),("woman",dict(x=1050,y=1000,h=620,lean=-0.2)),tag("PRIYA'S HOUR: SATURDAY")],WARM,318),"Saturday block appears (blue); Priya joins")
put(94,'S',room([*fridge(2),lt("AN EXPERIMENT, NOT A RULE",150,48,CC)],WARM,318),"static calendar")
# ---- S14
put(95,'M',sc(DUSK,["room",dict(floor=980,seed=180)],[("door",dict(x=800,y=980,h=640,w=300,open=0.8,light=True)),*jstand(1150,660,0.3),R(1110,660,1190,760,BAG),("woman",dict(x=1500,y=1000,h=620,lean=-0.3)),*cradle(1440,700),tag("THE FIRST THURSDAY")],10,0.1),"doorway: Daniel with bag; Priya cradles the baby")
put(96,'M',sc(DUSK,["room",dict(floor=980,seed=180)],[("door",dict(x=800,y=980,h=640,w=300,open=0.8,light=True)),*jstand(1000,660,0.8),R(960,660,1040,760,BAG),("woman",dict(x=1500,y=1000,h=620,lean=-0.3)),*cradle(1440,700),tag("THE OLD GUILT")],-10,0.1),"he hesitates; steps back")
put(97,'M',sc(DUSK,["room",dict(floor=980,seed=180)],[("door",dict(x=800,y=980,h=640,w=300,open=0.8,light=True)),*jstand(700,660,0.1),R(660,660,740,760,BAG),("woman",dict(x=1500,y=1000,h=620,lean=-0.2)),*cradle(1440,700),lt("GO.",150,80,CC)],10,0.1),"Priya says go; he steps to the door")
def pitch(x1,x2,b,note=None):
    o=[R(0,700,2000,980,(70,86,60,255)),*goal(1750),("disc",dict(x=b,y=920,r=16,c=(236,230,214,255))),*[q for p_ in [(900,1),(1150,-1),(1400,0)] for q in player(*p_)],("man",dict(x=x1,y=980,h=330,lean=x2,col=(200,90,70,255)))]
    if note: o.append(lt(note,150,40,GR))
    return sc(CAFE,["room",dict(floor=980,seed=319)],o,10,0.1)
put(99,'M',pitch(600,0.2,800,"A SHORTENED GAME, WITHIN THE HOUR"),"Daniel on the pitch, chasing the ball")
put(100,'M',pitch(950,0.6,1200,"A LITTLE SLOWER THAN HE USED TO BE"),"he moves up the pitch")
put(101,'M',pitch(1250,-0.3,1500,"HE MISSES A PASS. SAM LAUGHS."),"missed pass; ball rolls past")
put(102,'M',sc(DUSK,["room",dict(floor=980,seed=320)],[*jstand(700,660,0.2),("text",dict(s="~ ~ ~",x=900,y=360,px=60,c=CC)),R(0,930,2000,980,(70,64,60,255)),tag("ON THE WALK HOME, HE'S HUMMING")],-10,0.1),"walking home, humming notes appear")
put(104,'M',sc(CAFE,["room",dict(floor=980,seed=326)],[R(0,930,2000,980,(176,160,130,255)),*jstand(450,640,0.2),R(640,860,790,925,(60,66,82,255)),R(660,800,770,860,(70,76,92,255)),L(((660,830),(570,790),(550,800)),10,DARK),L(((480,520),(550,650),(550,798)),14,DARK),("disc",dict(x=672,y=952,r=26,c=DARK)),("disc",dict(x=770,y=952,r=26,c=DARK)),("woman",dict(x=1500,y=1000,h=620,lean=0.7,col=(200,90,70,255))),R(1450,940,1510,975,(236,230,214,255)),lt("SATURDAY: DANIEL HAS THE BABY, PRIYA GOES FOR HER RUN",150,38,GR)],10,0.1),"Saturday: Daniel with the stroller, Priya leaves for her run")
# ---- S15
put(105,'M',room([*phone_on_table(1000,760,"BOOK","",170),R(600,760,1400,784,WOOD),*isit(450,950,480,0.8),*chair(450),tag("EARLIER THAT WEEK: BOOKING A CHECK-UP")],NIGHT,321),"flashback: he books; phone on table")
put(106,'M',sc(WARM,["room",dict(floor=980,seed=171)],[*exam_bench(),*isit(780,830,480,0.3),("woman",dict(x=1450,y=1000,h=640,lean=-0.4,col=(70,150,150,255))),R(1330,640,1420,730,PAPER),R(400,300,760,520,(190,196,200,255)),tag("THE APPOINTMENT: TELLING THE DOCTOR ABOUT THE NIGHTS")],-10,0.1),"doctor takes his history; he talks")
put(107,'M',sc(WARM,["room",dict(floor=980,seed=171)],[*exam_bench(),*isit(780,830,480,0.7),("woman",dict(x=1450,y=1000,h=640,lean=-0.2,col=(70,150,150,255))),R(1330,640,1420,730,PAPER),R(900,700,960,780,(236,230,214,255))],10,0.1),"doctor writes; follow-up slip handed over")
put(108,'S',room([R(600,760,1400,784,WOOD),R(620,784,644,980,WOOD),R(1356,784,1380,980,WOOD),R(900,660,1100,760,PAPER),("text",dict(s="FOLLOW-UP",x=1000,y=710,px=36,c=DARK)),tag("THEY AGREE ON A FOLLOW-UP")],WARM,322),"follow-up slip on table; static")
# ---- S16 safety
def cardsc(a,b=None,px=48,c=None):
    cs=[*cardp(300,240,1700,460,a,px)]
    if b: cs+=[*cardp(300,500,1700,720,b,px)]
    return sc(NIGHT,["wall",{}],cs,10,0.07)
put(109,'C',cardsc("THIS IS GENERAL INFORMATION, NOT A DIAGNOSIS",None,52),"safety card (exempt)")
put(110,'C',cardsc("LOW MOOD, HOPELESSNESS OR DIFFICULTY COPING THAT PERSISTS:","CONTACT A HEALTHCARE PROFESSIONAL",44),"safety card (exempt)")
put(111,'C',sc(NIGHT,["wall",{}],[*cardp(300,200,1700,380,"THOUGHTS OF HARMING YOURSELF OR YOUR BABY: SEEK PROFESSIONAL HELP PROMPTLY",38),*cardp(300,410,1700,590,"UNWANTED FRIGHTENING THOUGHTS ARE NOT THE SAME",44),*cardp(300,620,1700,790,"AS WANTING TO ACT ON THEM, BUT THEY DESERVE ASSESSMENT",42)],10,0.07),"safety cards incl. unwanted thoughts line (exempt)")
put(113,'C',sc(NIGHT,["wall",{}],[*cardp(300,200,1700,380,"IMMEDIATE DANGER, OR YOU MIGHT ACT ON THOSE THOUGHTS",40),*cardp(300,410,1700,590,"IF POSSIBLE, HAVE A SAFE CAREGIVER WITH THE BABY",44),*cardp(300,620,1700,790,"CALL YOUR LOCAL EMERGENCY NUMBER NOW",52)],10,0.07),"emergency card with safe-caregiver line (exempt)")
put(114,'C',cardsc("IN THE US: CALL OR TEXT 988","CRISIS SUPPORT",56),"988 card (exempt)")
# ---- S17
def idx(n,date=False,hand=False):
    o=[R(300,760,1700,784,WOOD),R(320,784,344,980,WOOD),R(1656,784,1680,980,WOOD)]
    cards=["WHAT'S MINE","ONE HOUR","ONE CONVERSATION"]
    for i in range(n): o+=[R(420+i*500,520,820+i*500,740,PAPER),("text",dict(s=cards[i],x=620+i*500,y=630,px=36,c=DARK))]
    if date: o+=[R(1020,690,1220,704,(20,20,90,255)),R(1220,682,1420,720,SK),("text",dict(s="THU",x=1120,y=670,px=30,c=PEN))]
    return o
put(115,'M',room([*idx(1),tag("NAME ONE ACTIVITY THAT MATTERS")],NIGHT,323),"first index card placed")
put(116,'M',room([*idx(2),tag("A SMALL BREAK, SAFE CHILDCARE")],NIGHT,323,-10),"second index card placed")
put(117,'M',room([*idx(3),tag("TALK ABOUT HOW YOU'RE BOTH DOING")],NIGHT,323),"third card placed")
put(118,'M',room([*idx(3,True),tag("A DATE ON THE CALENDAR")],NIGHT,323,-10),"his hand writes a date")
# ---- S18 guitar
put(119,'M',kit([R(1300,700,1700,780,(60,44,36,255)),R(1300,600,1700,700,(40,30,26,255)),("disc",dict(x=1400,y=740,r=60,c=(150,96,56,255))),("disc",dict(x=1500,y=735,r=45,c=(150,96,56,255))),L(((1540,730),(1690,700)),14,(120,80,50,255)),R(1260,540,1300,780,(60,44,36,255)),*jstand(950,660,0.7),R(1070,700,1130,730,SK),tag("A MONTH LATER: HE OPENS THE CASE")]),"the case is open with the guitar inside; he reaches for it")
put(120,'M',gscene(0.2,-20,note="HE'S RUSTY"),"he fumbles the first chord")
put(121,'M',gscene(0.65,30,note="THE FIRST CHORD BUZZES"),"hand shifts along the neck; strum")
put(122,'S',room([*nursery(),tag("UPSTAIRS, NOTHING WAKES")],WARM,183),"nursery cutaway; static")
put(123,'M',gscene(0.4,-10,[*DOOR,("woman",dict(x=1500,y=1000,h=620,lean=-0.2))],"PRIYA LEANS IN THE DOORWAY"),"Priya at the door listening; hands move")
put(124,'M',gscene(0.55,15,[*DOOR],"SOME PARTS CHANGED, SOME ARE STILL THERE"),"he keeps playing")
put(125,'S',room([("clock",dict(x=1000,y=330,r=110,hh=9,mm=0)),*form(400,300,520,330,"FOLLOW-UP APPOINTMENT",4),R(460,470,820,530,(120,170,120,255)),("text",dict(s="FOLLOW-UP",x=640,y=500,px=30,c=DARK)),lt("THE FOLLOW-UP IS ON THE CALENDAR",150,40,CC)],WARM,324),"calendar with the follow-up; static")
put(126,'M',gscene(0.3,0,[*DOOR],"STILL HIS LIFE"),"last guitar beat")
# ---- S19
put(127,'M',sc(DUSK,["room",dict(floor=980,seed=325)],[R(0,900,2000,980,(70,52,44,255)),*chair(700,950),*isit(700,950,480,0.5),*gtr(780,850,0.3,0),("woman",dict(x=1300,y=900,h=600,lean=-0.2)),R(1500,680,1560,740,(40,44,52,255)),("disc",dict(x=1530,y=700,r=10,c=(120,200,120,255))),lt("THE END",150,44,GR)],10,0.1),"porch: guitar, Priya, monitor; slow fade")
put(129,'C',sc(NIGHT,["wall",{}],[("text",dict(s="GROUNDED MAN",x=1000,y=450,px=130,c=CG)),("text",dict(s="UNDERSTAND YOURSELF. UNDERSTAND OTHERS.",x=1000,y=620,px=46,c=CC))],10,0.0),"brand card, last seconds")
_items=sorted(((k if isinstance(k,float) else _TL[k][2]),k) for k in E)
SCENES=[(k,E[k][1]) for _,k in _items]
CATS={k:E[k][0] for k in E}
