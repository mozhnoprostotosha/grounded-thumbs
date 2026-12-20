import importlib.util,sys
sys.path.insert(0,'/mnt/project-files/youtube/dark-src3')
_s=importlib.util.spec_from_file_location('m76p','/mnt/project-files/youtube/dark-src3/specs/76proof.py');_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m)
globals().update({k:getattr(_m,k) for k in dir(_m) if not k.startswith('_') and k not in('SCENES',)})
TOP=885
BAS=(150,112,70,255)
def tt(x,state="down",rec=True):
    y=TOP
    o=[R(x,y-46,x+440,y,(44,44,50,255)),R(x+20,y-58,x+400,y-46,(26,26,30,255))]
    if rec: o+=[R(x+50,y-66,x+370,y-58,(14,14,16,255)),R(x+190,y-70,x+230,y-58,(190,70,60,255))]
    o.append(("line",dict(pts=((x+420,y-130),(x+330,y-72) if state=="down" else (x+395,y-190)),w=9,c=GR)))
    o.append(R(x+408,y-136,x+432,y-46,(60,60,66,255)))
    return o
def tttop(x,y,state="down"):
    o=[R(x-420,y-340,x+420,y+340,(44,44,50,255)),("disc",dict(x=x,y=y,r=300,c=(16,16,18,255)))]
    for r_ in (250,205,160): o.append(("icon",dict(k="ring",x=x,y=y,s=r_*2,glw=0.0)))
    o+=[("disc",dict(x=x,y=y,r=70,c=(190,70,60,255))),("disc",dict(x=x,y=y,r=8,c=(20,20,20,255))),("disc",dict(x=x+340,y=y-250,r=26,c=GR))]
    end=(x+150,y-40) if state=="down" else (x+330,y-210)
    o.append(("line",dict(pts=((x+340,y-250),(x+350,y-110),end),w=12,c=GR)))
    return o
def chairb(x,full=True):
    o=[R(x,700,x+260,730,WOOD),R(x+10,730,x+34,980,WOOD),R(x+226,730,x+250,980,WOOD),R(x+10,430,x+34,700,WOOD)]
    o+=[R(x+40,590,x+240,700,BAS),R(x+34,580,x+246,596,(120,90,56,255))]
    if full: o+=[R(x+60,540,x+150,590,CLOTH[0]),R(x+130,530,x+220,590,CLOTH[1]),R(x+90,505,x+180,552,CLOTH[2])]
    return o
def jon(x,bow=0.5,head=False,h=520): return [*isit(x,950,h,bow),*(hp(x,950,h) if head else [])]
def K(pal,back,front,pan=10,zoom=0.1,room=None): return sc(pal,room or KIT,[*back,("table",dict(x=1000,y=980,w=1300,cups=0)),*front],pan,zoom)
def WALL(pal,items,pan=10,zoom=0.1): return sc(pal,["wall",{}],items,pan,zoom)
def stack(x,n=3,c=0):
    return [R(x,TOP-26*(k+1),x+150,TOP-26*k,CLOTH[(c+k)%3]) for k in range(n)]
def mailp(x,k,c): return [R(x,TOP-14*(k+1),x+130,TOP-14*k,c)]
def fridge(x=1380,w=420,list_=True,note=True,y0=240):
    o=[R(x,y0,x+w,980,(200,200,196,255)),R(x+10,y0+330,x+w-10,y0+336,(150,150,146,255))]
    if list_: o+=[*form(x+60,y0+60,w-120,230,"OPTIONAL LIST",4),R(x+w/2-20,y0+44,x+w/2+20,y0+66,(170,70,60,255))]
    if note: o+=[*form(x+90,y0+370,w-180,120,"PICKUP TOMORROW",1)]
    return o
def car(x,y=960):
    return [R(x,y-130,x+420,y-40,(70,76,92,255)),R(x+90,y-210,x+330,y-130,(60,66,82,255)),("icon",dict(k="ring",x=x+90,y=y-30,s=110,glw=0.0)),("icon",dict(k="ring",x=x+330,y=y-30,s=110,glw=0.0))]
def jstand(x,h=660,lean=0.0): return isaac(x,1000,h,lean)
def clock(x,y,hh,mm): return [("clock",dict(x=x,y=y,r=105,hh=hh,mm=mm))]
CAFE2=CAFE
SCENES=[
 (0,WALL(WARM,[*tttop(1000,540,"up"),*sleeve(250,880),lt("FICTIONAL STORY",150,44,GR)],10,0.1)),
 (1,K(WARM,[*chairb(1500),*jon(450,0.4,True)],[*tt(800,"up"),*sleeve(1300,TOP)],12,0.1)),
 (2,WALL(WARM,[*tttop(1000,540,"down")],-10,0.12)),
 (3,K(WARM,[*chairb(1500),*jon(450,0.9,True)],[*tt(800,"up"),*sleeve(1300,TOP)],10,0.12)),
 (4,K(DUSK,[*chairb(1500),*jstand(700,640,0.1),*clock(300,380,7,25)],[*tt(1000,"up"),lt("JONAH, 35 · FICTIONAL STORY",150,52,CG)],-10,0.1)),
 (6,K(DUSK,[*chairb(1500,True),*jon(500,0.6)],[*tt(800,"up"),*clock(1500,400,7,26)][:0]+[*tt(800,"up"),lt("NOTHING IS WAITING",150,64,CG)],10,0.1)),
 (8,K(WARM,[*chairb(1500),*jon(450,0.9,True)],[*tt(800,"up"),*sleeve(1300,TOP)],-10,0.12)),
 # S02 handoff
 (10,sc(DUSK,["room",dict(floor=980,seed=130)],[("door",dict(x=900,y=980,h=640,w=300,open=0.8,light=True)),("woman",dict(x=1350,y=1000,h=640,lean=0.2)),("man",dict(x=1050,y=1000,h=330,col=(30,34,44,255))),R(975,735,1022,855,(170,70,60,255)),*jstand(450,660,0.4),*car(1500)],10,0.1)),
 (11,sc(DUSK,["room",dict(floor=980,seed=130)],[("door",dict(x=900,y=980,h=640,w=300,open=0.8,light=True)),("man",dict(x=1050,y=1000,h=330,col=(30,34,44,255))),R(975,735,1022,855,(170,70,60,255)),R(1250,850,1400,930,(90,60,40,255)),R(1250,930,1290,980,(60,48,36,255)),R(1330,930,1370,980,(60,48,36,255)),*jstand(450,660,0.4)],-10,0.1)),
 (12,sc(DUSK,["room",dict(floor=980,seed=131)],[*fridge(1200,500),*form(1260,700,300,160,"TOMORROW AFTER SCHOOL",2),*jstand(600,660,0.2)],10,0.1)),
 (13,sc(DUSK,["room",dict(floor=980,seed=130)],[("woman",dict(x=1350,y=1000,h=640,lean=0.2)),("man",dict(x=1050,y=1000,h=330,col=(30,34,44,255))),R(975,735,1022,855,(170,70,60,255)),*car(1550),*jstand(500,660,0.3)],-10,0.1)),
 (15,sc(DUSK,["room",dict(floor=980,seed=130)],[*car(1100,960),("woman",dict(x=1250,y=1000,h=420,lean=-0.3)),("man",dict(x=1700,y=1000,h=330,col=(30,34,44,255))),R(1625,735,1672,855,(170,70,60,255)),*jstand(450,660,0.5)],10,0.1)),
 (16,sc(DUSK,["room",dict(floor=980,seed=132)],[("door",dict(x=1100,y=980,h=640,w=300,open=0.0,light=False)),*jstand(650,660,0.2)],-10,0.1)),
 # S03 kitchen
 (17,sc(WARM,KIT,[("clock",dict(x=300,y=380,r=110,hh=7,mm=20)),R(600,700,1100,720,WOOD),*[R(620+k*110,520,700+k*110,700,(180,176,168,255)) for k in range(4)],*chairb(1500),*jstand(1150,660,0.3)],10,0.1)),
 (18,sc(WARM,KIT,[R(600,700,1100,720,WOOD),*[R(620+k*110,520,700+k*110,700,(180,176,168,255)) for k in range(4)],R(1200,860,1500,884,(190,190,186,255)),*jstand(1000,660,0.4),*chairb(1650)],-10,0.1)),
 (19,K(WARM,[*chairb(1100),*jstand(600,660,0.3)],[],10,0.12)),
 (20,K(WARM,[*chairb(1100),*jstand(600,660,0.1),*sleeve(1500,TOP)],[],-10,0.1)),
 (21,K(DUSK,[*jstand(800,660,0.1),*chairb(1500)],[*clock(300,300,7,22)] if False else [],10,0.1)),
 (22,K(DUSK,[*jstand(700,660,0.2),*chairb(1500),*clock(300,380,7,25)],[("text",dict(s="25 MINUTES",x=1100,y=200,px=80,c=CG))],-10,0.1)),
 (23,K(DUSK,[*jon(500,0.3),*chairb(1500)],[*tt(900,"up"),*[R(1450,TOP-24*(k+1),1600,TOP-24*k,[(150,112,70,255),(120,100,150,255)][k%2]) for k in range(3)]],10,0.1)),
 (24,K(DUSK,[*jon(500,0.8),*chairb(1500)],[*tt(900,"up")],-10,0.12)),
 # S04 record
 (25,K(WARM,[*jon(450,0.4)],[*tt(800,"up"),*sleeve(1300,TOP)],10,0.1)),
 (26,WALL(WARM,[*sleeve(800,800),R(1100,300,1500,480,(236,230,214,255)),("text",dict(s="NOT A LESSON",x=1300,y=390,px=48,c=(40,40,46,255))),lt("NOT TO LEARN. NOT FOR LATER.",150,56,CG)],12,0.1)),
 (27,WALL(WARM,[*tttop(1000,540,"up")],-10,0.1)),
 (28,WALL(WARM,[*tttop(1000,540,"down")],10,0.12)),
 (29,K(WARM,[*jon(450,0.9,True)],[*tt(800,"up")],10,0.1)),
 (31,K(DUSK,[*jstand(700,660,0.2)],[*tt(1000,"up")],-10,0.1)),
 (33,K(WARM,[*chairb(1500),*jon(450,0.4,True)],[*tt(800,"down"),*sleeve(1300,TOP),("disc",dict(x=1330,y=TOP-150,r=28,c=(120,80,50,255))),("disc",dict(x=1330,y=TOP-150,r=19,c=(236,230,214,255)))],12,0.1)),
 # S05 mail/list
 (34,K(WARM,[*jon(450,0.7)],[*mailp(750,0,PAPER),*mailp(750,1,(190,70,60,255)),*mailp(950,0,PAPER),*tt(1250,"up")],10,0.1)),
 (35,sc(WARM,KIT,[*fridge(1500,420,list_=True,note=True),*stack(700,3),*stack(900,2,1),*jstand(1150,660,0.4)],-10,0.1)),
 (36,K(WARM,[*jon(450,0.5)],[*form(800,720,260,170,"OPTIONAL LIST",4),*mailp(1150,2,PAPER),*mailp(1150,3,(190,70,60,255))],10,0.12)),
 (37,sc(WARM,KIT,[*chairb(1500),*jstand(900,660,0.1),*[R(400+k*120,540,480+k*120,700,[(120,100,70,255),(90,110,130,255)][k%2]) for k in range(4)]],-10,0.1)),
 (38,WALL(WARM,[*jstand(900,700,0.0),("text",dict(s="JONAH'S STORY",x=1500,y=420,px=90,c=CG)),("text",dict(s="NOT A RULE FOR EVERY MAN",x=1500,y=540,px=48,c=CC))],10,0.1)),
 (39,K(WARM,[*jon(450,0.6)],[*form(800,720,260,170,"OPTIONAL LIST",4),*tt(1250,"up")],-10,0.1)),
 (40,K(WARM,[*chairb(1500),*jon(450,0.5)],[*tt(800,"up"),*sleeve(1300,TOP),lt("HINGE · CLOSET · GARAGE",150,44,CC)],10,0.1)),
 # S06
 (41,WALL(DUSK,[*cardp(450,380,1000,600,"MISSED PICKUP",54),*cardp(1200,380,1750,600,"A BREAK, NO ONE LET DOWN",44),*jstand(250,500,0.0),lt("GUILT, IN DIFFERENT CIRCUMSTANCES",150,52,CG)],10,0.07)),
 (42,WALL(DUSK,[*cardp(750,360,1450,560,"A BROKEN PROMISE",58),R(1000,640,1200,700,(170,70,60,255)),*jstand(300,520,0.0),lt("WORTH LISTENING TO",150,64,CG)],-10,0.07)),
 (43,K(DUSK,[*jon(450,0.4,True)],[*tt(800,"up"),*form(1250,730,260,150,"25 MIN BREAK",1)],10,0.1)),
 (44,WALL(DUSK,[*jstand(500,700,0.1),("bubbles",dict(lines=("GUILTY ≠ WRONG".replace("≠","DOESN'T MEAN"),),x=1400,y=380,w=800))],-10,0.1)),
 (45,K(DUSK,[*jon(450,0.6)],[*form(800,720,360,180,"EVERY MINUTE MUST BE USEFUL",2),*tt(1300,"up")],10,0.12)),
 (46,K(DUSK,[*jon(450,0.8)],[*cardp(800,720,1000,860,"URGENT?",34),*cardp(1050,720,1250,860,"OR LOUD?",34)],-10,0.1)),
 (47,K(DUSK,[*jstand(500,660,0.3),*chairb(1500)],[*form(900,720,300,160,"TOMORROW: PICKUP",1),*form(1250,720,300,160,"BILLS: PAID",1)],10,0.1)),
 # S07 Tonietto source
 (48,srcc(GREYP,"TONIETTO, MALKOC, RECZEK & NORTON, 2021","JOURNAL OF EXPERIMENTAL SOCIAL PSYCHOLOGY","FOUR STUDIES")),
 (49,sc(CAFE,["wall",{}],[*cardp(400,340,900,560,"ILLUSTRATION: A READING PROMPT",34),R(1000,300,1700,640,(40,46,60,255)),("disc",dict(x=1350,y=470,r=80,c=(207,169,104,255))),R(1230,560,1470,590,(207,169,104,255)),lt("AN ORIGINAL ILLUSTRATION",150,48,GR)],10,0.07)),
 (50,sc(CAFE,["wall",{}],[*cardp(380,420,980,640,"\"LEISURE IS A WASTE OF TIME\"",34),*[("man",dict(x=1300,y=1000,h=560))],R(1500,540,1760,620,(207,169,104,255)),lt("BELIEF AND ENJOYMENT",150,56,CG)],-10,0.07)),
 (51,sc(CAFE,["wall",{}],[R(300,300,900,700,(40,46,60,255)),R(1100,300,1700,700,(40,46,60,255)),("disc",dict(x=600,y=500,r=90,c=(207,169,104,255))),("disc",dict(x=1400,y=500,r=90,c=(207,169,104,255))),*cardp(300,740,900,830,"CALM PROMPT",34),*cardp(1100,740,1700,830,"\"WASTEFUL\" PROMPT",34),lt("IN TWO EXPERIMENTS",150,64,CG)],10,0.07)),
 (52,sc(GREYP,["wall",{}],[*cardp(450,380,1050,560,"ENJOYMENT OF LEISURE",40),*cardp(1150,380,1750,560,"NOT MENTAL ILLNESS",40),*jstand(1000,500,0.0),lt("CAREFUL, WITH LIMITS",150,60,CG)],-10,0.07)),
 # S08 sofas
 (53,WALL(CAFE,[*cardp(750,380,1450,560,"WHAT ABOUT RE-LABELING IT?",40),lt("THE NUANCE",150,80,CG)],10,0.07)),
 (54,sc(CAFE,["room",dict(floor=980,seed=133)],[R(300,720,1000,980,(90,70,60,255)),R(1150,720,1850,980,(90,70,60,255)),R(380,300,920,560,(40,46,60,255)),("disc",dict(x=650,y=430,r=70,c=(207,169,104,255))),*cardp(420,620,880,700,"CALLED PRODUCTIVE",32),("man",dict(pose="sit",x=1350,y=900,h=480,lean=0.5)),lt("NOT RELIABLY MORE ENJOYABLE",150,50,CG)],10,0.1)),
 (55,WALL(CAFE,[*cardp(400,380,1000,560,"ONE STUDY DESIGN",44),*cardp(1150,380,1750,560,"NOT A UNIVERSAL RULE",44),("icon",dict(k="scale",x=1100,y=720,s=200,glw=0.1))],-10,0.07)),
 (56,K(WARM,[*jon(450,0.4,True)],[*tt(800,"down"),*sleeve(1300,TOP),lt("NO PURPOSE NEEDED",150,64,CG)],10,0.1)),
 (57,K(WARM,[*chairb(1500),*jon(450,0.4,True)],[*tt(800,"down"),*sleeve(1300,TOP),lt("NO PURPOSE NEEDED",150,52,CC)],-10,0.1)),
 (58,K(WARM,[*jon(450,0.4,True)],[*tt(800,"down"),*sleeve(1300,TOP),lt("IT CAN JUST BE AN ALBUM",150,60,CG)],10,0.1)),
 (59,sc(CAFE,["room",dict(floor=980,seed=134)],[R(250,720,950,980,(90,70,60,255)),R(1150,720,1850,980,(90,70,60,255)),R(320,300,880,560,(40,46,60,255)),R(1220,300,1780,560,(40,46,60,255)),("disc",dict(x=600,y=430,r=70,c=(207,169,104,255))),("disc",dict(x=1500,y=430,r=70,c=(207,169,104,255))),("man",dict(pose="sit",x=700,y=900,h=480,lean=0.2)),("man",dict(pose="sit",x=1600,y=900,h=480,lean=0.9)),lt("TWO EVENINGS, THE SAME SHOW",150,56,CG)],10,0.1)),
 (61,sc(CAFE,["room",dict(floor=980,seed=134)],[R(1150,720,1850,980,(90,70,60,255)),R(1220,300,1780,560,(40,46,60,255)),("disc",dict(x=1500,y=430,r=70,c=(207,169,104,255))),("man",dict(pose="sit",x=1600,y=900,h=480,lean=0.9)),("clock",dict(x=500,y=420,r=130,hh=9,mm=5)),("bubbles",dict(lines=("I COULD HAVE DONE...",),x=900,y=700,w=700)),lt("COUNTING WHAT HE COULD HAVE DONE",150,50,CG)],-10,0.1)),
 # S09 Koo
 (63,srcc(GREYP,"KOO ET AL., 2026","EVERYDAY LEISURE","ASSOCIATIONS, NOT CAUSATION")),
 (64,sc(GREYP,["wall",{}],[*phone_in(1100,620,260,("ANY GUILT","RIGHT NOW?")),lt("FOUR STUDIES · EVERYDAY MOMENTS",150,52,CG)],10,0.07)),
 (65,WALL(GREYP,[*cardp(450,380,1000,600,"GREATER PRONENESS",44),*cardp(1150,380,1750,600,"POORER LEISURE · LOWER WELL-BEING",34),lt("A LINK, NOT A CAUSE",150,64,CG)],-10,0.07)),
 (66,WALL(GREYP,[*cardp(300,380,700,580,"WOMEN",50),*cardp(760,380,1160,580,"YOUNGER ADULTS",42),*cardp(1220,380,1700,580,"LOWER SOCIOECONOMIC STATUS",34),lt("MORE FREQUENTLY REPORTED BY",150,52,CC)],10,0.07)),
 (67,K(GREYP,[*jon(450,0.8)],[*cardp(900,720,1250,830,"LEISURE SPENT ALONE",34)],-10,0.1)),
 (68,WALL(GREYP,[*jstand(500,700,0.0),*jstand(1100,700,0.0),("man",dict(x=1700,y=1000,h=640,col=(36,38,48,255))),lt("SO IT ISN'T UNIQUE TO MEN",150,64,CG)],10,0.08)),
 (69,WALL(GREYP,[*crowd_row(),lt("JONAH IS ONE EXAMPLE",150,64,CG)] if False else [*[("man",dict(x=250+k*230,y=1000,h=420+(k%3)*40,col=(26,26,32,255))) for k in range(8)],*jstand(1100,700,0.0),lt("ONE EXAMPLE OF A MUCH BROADER EXPERIENCE",150,50,CG)],-10,0.08)),
 (70,WALL(GREYP,[*cardp(550,380,1650,560,"NOT THE SAME FOR EVERYONE",54),*jstand(1100,500,0.0)],10,0.07)),
 # S10 compromise
 (71,K(WARM,[*jon(450,0.5)],[*tt(1250,"up"),("laptop",dict(x=850,y=860,w=420,lines=3))],10,0.1)),
 (72,K(WARM,[*jon(450,0.6)],[("laptop",dict(x=850,y=860,w=420,lines=3)),*cardp(1200,700,1620,820,"ALBUM REVIEW: 4 STARS?",30),*tt(1300,"up",False)[:0]],-10,0.1)),
 (73,K(WARM,[*jon(450,0.7)],[("laptop",dict(x=850,y=860,w=420,lines=4)),*form(1250,690,300,200,"PLAYLIST",4)],10,0.12)),
 (74,K(WARM,[*jon(450,0.8)],[("laptop",dict(x=850,y=860,w=420,lines=5)),*form(1250,690,300,200,"RANK THE TRACKS",4)],-10,0.12)),
 (75,K(WARM,[*jon(450,0.9)],[("laptop",dict(x=850,y=860,w=420,lines=5)),*tt(1300,"up"),*sleeve(1760,TOP)],10,0.1)),
 (76,WALL(WARM,[*tttop(1000,540,"up"),lt("UNPLAYED",150,80,CG)],-10,0.08)),
 (77,K(WARM,[*jon(450,0.7)],[("laptop",dict(x=850,y=860,w=420,lines=5)),*form(1250,690,300,200,"TASK LIST",4),*tt(1600,"up")][:3],10,0.1)),
 (78,K(WARM,[*jon(450,0.4)],[*tt(900,"up"),*sleeve(1400,TOP),lt("NOT LAZY. NOT UNDISCIPLINED.",150,56,CG)],-10,0.1)),
 (79,K(WARM,[*jon(450,0.8)],[("clock",dict(x=1300,y=500,r=140,hh=8,mm=0)),("text",dict(s="WHAT IS THIS MINUTE FOR?",x=1300,y=320,px=54,c=CG))],10,0.1)),
 # S11 facts
 (80,WALL(NIGHT,[*cardp(500,380,1700,560,"GUILT ISN'T ALWAYS IMAGINARY",56),*jstand(1100,500,0.0)],10,0.07)),
 (81,sc(NIGHT,KIT,[*[("man",dict(x=500+k*380,y=1000,h=420,col=(26,26,32,255))) for k in range(3)],*cardp(380,300,700,420,"TOO LITTLE TIME",30),*cardp(760,300,1080,420,"CARE WORK",30),*cardp(1140,300,1460,420,"TOO LITTLE MONEY",30)],-10,0.08)),
 (82,sc(NIGHT,KIT,[*form(400,520,300,380,"RENT DUE",3),("man",dict(x=1300,y=1000,h=330,col=(30,34,44,255))),R(1225,735,1272,855,(170,70,60,255)),*jstand(900,660,0.2),lt("REAL OBLIGATIONS",150,56,CG)],10,0.08)),
 (83,K(NIGHT,[*jon(450,0.4)],[("calendar",dict(x=1000,y=480,w=380,mark=(2,),cross=(),month="THU")),*form(1300,700,300,180,"CHECKLIST",3)],10,0.1)),
 (84,K(NIGHT,[*jon(450,0.4)],[*form(800,690,260,200,"PICKUP TOMORROW",2),R(1100,720,1140,760,(60,140,80,255))],-10,0.1)),
 (85,K(NIGHT,[*jon(450,0.4)],[*form(800,690,260,200,"BILLS: PAID",2),R(1100,720,1140,760,(60,140,80,255))],10,0.1)),
 (86,K(NIGHT,[*jon(450,0.4),*chairb(1500)],[*form(800,690,260,200,"LAUNDRY: NO DEADLINE",2)],-10,0.1)),
 (87,K(NIGHT,[*jon(450,0.3,True)],[*tt(800,"up"),*sleeve(1300,TOP),lt("TONIGHT, HE HAS ROOM",150,64,CG)],10,0.1)),
 (88,sc(NIGHT,KIT,[("man",dict(x=500,y=1000,h=560,col=(26,26,32,255))),("man",dict(x=1000,y=1000,h=520,col=(26,26,32,255))),*jstand(1500,640,0.0),lt("NOT EVERYONE DOES. NOT A CHARACTER FLAW.",150,48,CG)],-10,0.1)),
 (89,card(NIGHT,[("IT'S A CONSTRAINT.",110,CG,470)])),
 (90,sc(NIGHT,KIT,[*jstand(900,660,0.1),*cardp(1250,330,1850,460,"TAKE GUILT SERIOUSLY",44)],10,0.08)),
 # S12 experiment
 (91,K(WARM,[*jon(450,0.5)],[*form(800,690,300,200,"AN EXPERIMENT",2)],10,0.1)),
 (92,K(WARM,[*chairb(1500),*jon(450,0.6)],[*tt(800,"up"),R(1300,700,1340,880,(236,230,160,255)),*form(1000,780,200,100,"URGENT OR LOUD?",1)],-10,0.1)),
 (93,K(WARM,[*jon(450,0.4)],[*form(750,700,300,190,"URGENT: DEAL WITH IT",2),*form(1100,700,300,190,"ARRANGE COVERAGE",2)],10,0.1)),
 (94,K(WARM,[*jon(450,0.4)],[*form(850,690,300,200,"NOT URGENT: A SMALL BREAK",2),*tt(1300,"up"),*sleeve(1760,TOP)],-10,0.1)),
 (95,K(WARM,[*jon(450,0.3,True)],[*tt(800,"down"),("text",dict(s="NO TIMER. NO SCORE.",x=1300,y=700,px=60,c=CG))],10,0.1)),
 (96,K(WARM,[*jon(450,0.3,True)],[*tt(800,"down"),*sleeve(1300,TOP),lt("NOT A PROJECT TO OPTIMIZE",150,52,CG)],-10,0.1)),
 (97,WALL(WARM,[*cardp(600,360,1600,540,"REST DOESN'T HAVE TO PAY FOR ITSELF",50),*jstand(1100,500,0.0)],10,0.07)),
 (98,K(WARM,[*jon(450,0.5)],[*form(900,740,200,130,"URGENT?",1),*form(1150,740,200,130,"OR LOUD?",1),R(880,730,1100,738,(236,230,160,255))],-10,0.1)),
 # S13 fridge
 (99,sc(WARM,KIT,[*fridge(1100,520),*jstand(600,660,0.4),*form(1320,700,300,140,"PICKUP TOMORROW: CONFIRMED",1)],10,0.1)),
 (100,sc(WARM,KIT,[*fridge(1100,520,False,True),*jstand(600,660,0.2),R(1230,500,1270,540,(60,140,80,255))],-10,0.12)),
 (101,sc(WARM,KIT,[*chairb(1500),*jstand(800,660,0.3),*clock(300,380,7,30)],10,0.1)),
 (102,sc(WARM,KIT,[*fridge(1100,520),*jstand(600,660,0.6),R(1380,520,1420,545,(170,70,60,255))],-10,0.1)),
 (103,sc(WARM,KIT,[*chairb(1100),*jstand(600,660,0.3)],10,0.1)),
 (104,sc(WARM,KIT,[*chairb(1100),*jstand(600,660,0.0),lt("NOTHING IMPORTANT HAS BEEN DROPPED",150,48,CG)],-10,0.1)),
 (105,K(WARM,[*jon(450,0.4)],[*form(750,690,320,200,"WHAT'S OWED",2),*form(1150,690,320,200,"WHAT'S ONLY LOUD",2)],10,0.1)),
 (106,sc(WARM,KIT,[*jstand(900,660,0.1),*fridge(1400,400,True,True)],-10,0.1)),
 # S14 listening
 (107,K(WARM,[*jon(450,0.4,True)],[*tt(800,"up"),*sleeve(1300,TOP)],10,0.1)),
 (108,WALL(WARM,[*tttop(1000,540,"down"),lt("BECAUSE HE WANTS IT",150,64,CG)],-10,0.1)),
 (109,K(WARM,[*jon(450,0.2,True)],[*tt(800,"down"),*sleeve(1300,TOP)],10,0.1)),
 (110,WALL(WARM,[*sleeve(700,860),*photo(1150,360,380,260),lt("A SONG FROM WHEN HE WAS TWENTY-TWO",150,50,CG)],12,0.1)),
 (111,K(WARM,[*jon(450,0.1,True)],[*tt(800,"down"),*sleeve(1300,TOP)],-10,0.12)),
 (112,sc(WARM,KIT,[*jstand(800,660,0.0),*clock(300,380,7,40),*chairb(1500)],10,0.1)),
 (113,K(WARM,[*jon(450,0.0,True)],[*tt(800,"down"),*fridge(1450,380,True,False)][:2],-10,0.1)),
 # S15 guilt returns
 (114,K(WARM,[*jon(450,0.3,True),*chairb(1500)],[*tt(800,"down")],10,0.1)),
 (115,K(WARM,[*jon(450,0.4,True),*chairb(1500)],[*tt(800,"down"),("bubbles",dict(lines=("LAUNDRY. THE HINGE.",),x=1300,y=300,w=800))],-10,0.1)),
 (116,K(WARM,[*jon(450,0.2,True)],[*tt(800,"down"),*sleeve(1300,TOP)],10,0.1)),
 (117,sc(WARM,KIT,[("window",dict(x0=1300,y0=200,x1=1850,y1=700)),R(1500,560,1700,660,(70,76,92,255)),*jstand(700,660,0.1),lt("LIKE A CAR PASSING OUTSIDE",150,56,CG)],-10,0.1)),
 (118,K(WARM,[*jon(450,0.2,True),*chairb(1500)],[*tt(800,"down"),*form(1250,700,260,170,"URGENT? NO.",1)],10,0.1)),
 (119,WALL(WARM,[*tttop(1000,540,"down"),lt("NOTHING HAS",150,72,CG)],-10,0.1)),
 (120,K(WARM,[*jon(450,0.1,True),*chairb(1500)],[*tt(800,"down")],10,0.1)),
 (121,K(WARM,[*jon(450,0.0,True),*chairb(1500)],[*tt(800,"down"),*sleeve(1300,TOP)],-10,0.12)),
 # S16 laundry
 (123,K(DUSK,[*chairb(1500),*jon(450,0.5)],[*tt(800,"up"),*sleeve(1300,TOP),*clock(1300,400,8,0)][:3],10,0.1)),
 (124,K(DUSK,[*chairb(1500,True),*jstand(500,660,0.2)],[*stack(800,1),*stack(1000,1,1)],-10,0.1)),
 (125,K(DUSK,[*chairb(1500,False),*jstand(500,660,0.2)],[*stack(800,2),*stack(1000,2,1),lt("A ROOM THAT ISN'T SPOTLESS",150,52,CG)],10,0.1)),
 (126,K(DUSK,[*chairb(1500,False),*jon(500,0.3)],[*stack(800,3),*stack(1000,2,1),*clock(1400,420,8,10)],-10,0.1)),
 (127,K(DUSK,[*chairb(1500,False),*jstand(500,660,0.1)],[*stack(800,3),*stack(1000,3,1),*tt(1300,"up"),*sleeve(1760,TOP)],10,0.1)),
 (128,K(DUSK,[*jon(500,0.2,True),*chairb(1500,False)],[*stack(800,3),*stack(1000,3,1),*tt(1300,"down")],-10,0.1)),
 # S17 viewers
 (129,sc(CAFE,["room",dict(floor=980,seed=140)],[*[("man",dict(x=700,y=1000,h=640,col=(30,32,40,255)))],R(1000,830,1700,860,WOOD),*form(1100,700,260,130,"SHIFT: 6 AM",1),*form(1400,700,260,130,"SHIFT: 6 PM",1),*clock(1500,420,9,40)],10,0.1)),
 (130,sc(CAFE,["room",dict(floor=980,seed=141)],[("woman",dict(x=700,y=1000,h=620,lean=0.2)),R(1000,700,1260,980,(150,120,100,255)),R(1040,740,1220,820,(236,230,214,255)),*form(1500,600,280,240,"BUS 40 MIN",1),*form(1500,860,280,100,"2ND JOB",1)],-10,0.1)),
 (131,sc(CAFE,["room",dict(floor=980,seed=142)],[*isaac(600,1000,640,0.2),*[R(1000,700,1500,720,WOOD),R(1100,640,1200,700,(120,100,70,255))],("clock",dict(x=1700,y=400,r=110,hh=7,mm=10)),lt("TEN MINUTES",150,52,CC)],10,0.1)),
 (132,sc(CAFE,["room",dict(floor=980,seed=142)],[*isaac(600,1000,640,-0.2),*cardp(1000,400,1500,560,"NOT THIS WEEK. THAT'S OKAY.",34)],-10,0.1)),
 (133,sc(NIGHT,["wall",{}],[*isit(600,950,520,0.5),("woman",dict(x=1300,y=1000,h=620,lean=-0.2)),lt("IF IT KEEPS GETTING IN THE WAY",150,52,CC)],10,0.1)),
 (134,card(NIGHT,[("NOT A DIAGNOSIS.",90,CC,400),("NOT TREATMENT.",90,CG,560)])),
 (135,sc(CAFE,["room",dict(floor=980,seed=143)],[*isaac(500,1000,660,0.2),("woman",dict(x=1000,y=1000,h=620)),("man",dict(x=1500,y=1000,h=560,col=(40,44,56,255))),lt("DIFFERENT FOR EVERYONE",150,64,CG)],-10,0.1)),
 # S18 week later
 (136,K(WARM,[*jon(450,0.4,True),*chairb(1500,False)],[*tt(800,"up"),*sleeve(1300,TOP),("calendar",dict(x=1500,y=420,w=300,mark=(3,),cross=(),month="WED"))][:3],10,0.1)),
 (137,WALL(WARM,[*tttop(1000,540,"down"),lt("ANOTHER TRACK",150,72,CG)],-10,0.1)),
 (138,sc(WARM,KIT,[*fridge(1100,520,True,True),*jstand(600,660,0.4)],10,0.1)),
 (139,K(WARM,[*jon(450,0.2,True)],[*tt(800,"down"),*sleeve(1300,TOP),*form(1500,720,200,130,"ONE ITEM LEFT",1)],-10,0.1)),
 (140,K(WARM,[*jon(450,0.3,True)],[*tt(800,"down"),("bubbles",dict(lines=("THE LIST...",),x=1300,y=320,w=600))],10,0.1)),
 (141,K(WARM,[*jon(450,0.1,True)],[*tt(800,"down"),*sleeve(1300,TOP)],-10,0.12)),
 (142,K(WARM,[*jon(450,0.1,True),*chairb(1500,False)],[*tt(800,"down"),*sleeve(1300,TOP)],10,0.1)),
 (143,WALL(WARM,[*tttop(1000,540,"down"),lt("NOTHING TO PROVE",150,72,CG)],-10,0.08)),
 (144,K(WARM,[*jon(450,0.0,True)],[*tt(800,"down"),*fridge(1450,380,True,False)][:2],10,0.1)),
 # S19 close
 (145,K(WARM,[*jon(450,0.2,True)],[*tt(800,"down"),*sleeve(1300,TOP)],-10,0.1)),
 (146,K(WARM,[*jon(450,0.1,True)],[*tt(800,"down"),*sleeve(1300,TOP),*fridge(1550,380,True,False)][:3],10,0.12)),
 (147,dict(pal=NIGHT,bg=["void",dict(gx=1100,gy=500)],cam=dict(pan=8,zoom=0.06),items=[("text",dict(s="GROUNDED MAN",x=1100,y=470,px=240,c=CG)),("line",dict(pts=((700,620),(1500,620)),w=8,c=CG))])),
 (148,dict(pal=NIGHT,bg=["void",dict(gx=1100,gy=500)],cam=dict(pan=8,zoom=0.06),items=[("text",dict(s="GROUNDED MAN",x=1100,y=470,px=240,c=CG)),("line",dict(pts=((700,620),(1500,620)),w=8,c=CG)),("text",dict(s="UNDERSTAND YOURSELF. UNDERSTAND OTHERS.",x=1100,y=760,px=70,c=CC))])),
]

# ---- v3 overrides (ChatGPT 41 review): break card runs
_JT=lambda lt_=None,state="up",alb=True,head=False,bow=0.5,extra=None,pan=10: K(WARM,[*chairb(1500),*jon(450,bow,head)],[*tt(800,state),*(sleeve(1300,TOP) if alb else []),*(extra or []),*([lt(lt_,150,50,CC)] if lt_ else [])],pan,0.1)
_FR=lambda x=1500,note=True,lst=False: sc(WARM,KIT,[*fridge(x,420,list_=lst,note=note),*stack(600,3),*chairb(900)],10,0.1)
_CAF=lambda items,pan=10: sc(CAFE,["room",dict(floor=980,seed=150)],items,pan,0.1)
_NEW={
 41:_JT(None,"up",True,True,0.4),
 42:sc(DUSK,["room",dict(floor=980,seed=160)],[("door",dict(x=900,y=980,h=640,w=300,open=0.8,light=True)),*clock(1500,380,3,40),R(1250,860,1700,884,WOOD),("phone",dict(x=1300,y=700,w=200,lines=("",))),lt("HYPOTHETICAL: A MISSED PICKUP",150,46,CC)],-10,0.1),
 43:_JT(None,"down",True,True,0.9),
 44:sc(WARM,KIT,[*fridge(1500,420,list_=False,note=True),*jstand(1000,660,0.3),R(500,700,900,720,WOOD),*stack(560,2),lt("GUILT DOESN'T MEAN WRONG",150,48,CC)],10,0.1),
 45:K(WARM,[*chairb(1500),*jon(450,0.6),*clock(1100,380,8,5)],[*tt(800,"up"),lt("EVERY MINUTE MUST BE USEFUL?",150,46,CC)],-10,0.1),
 46:K(WARM,[*chairb(1500),*jstand(650,660,0.2),*clock(300,380,8,5)],[*tt(1000,"up"),*sleeve(1500,TOP)],10,0.1),
 47:sc(WARM,KIT,[*fridge(1400,420,list_=True,note=True),*jstand(950,660,0.5)],-10,0.1),
 48:K(WARM,[*chairb(1500),*jon(450,0.5)],[("laptop",dict(x=850,y=860,w=420,lines=3)),*tt(1300,"up")],10,0.1),
 50:K(WARM,[*chairb(1500),*jon(450,0.7)],[("laptop",dict(x=850,y=860,w=420,lines=3)),lt("ILLUSTRATION · BELIEF AND ENJOYMENT",150,44,GR)],10,0.1),
 51:K(WARM,[*chairb(1500),*jon(450,0.5)],[("laptop",dict(x=850,y=860,w=420,lines=4)),*tt(1300,"up"),lt("ILLUSTRATION · TWO PROMPTS",150,44,GR)],-10,0.1),
 52:_JT("ENJOYMENT, NOT MENTAL ILLNESS","down",True,True,0.5),
 54:K(WARM,[*chairb(1500),*jon(450,0.6)],[("laptop",dict(x=850,y=860,w=420,lines=3)),*tt(1300,"up")],-10,0.1),
 55:sc(WARM,KIT,[*chairb(1500),*jstand(900,660,0.3),*stack(550,3)],10,0.1),
 59:K(WARM,[*chairb(1500),*jon(450,0.7)],[("laptop",dict(x=850,y=860,w=420,lines=4)),*tt(1300,"up",False)],10,0.1),
 61:K(WARM,[*chairb(1500),*jon(450,0.9)],[("laptop",dict(x=850,y=860,w=420,lines=2)),*tt(1300,"up")],-10,0.1),
 65:_CAF([R(900,720,1500,740,WOOD),R(950,740,970,980,WOOD),R(1430,740,1450,980,WOOD),*isit(800,950,500,0.5),("woman",dict(pose="sit",x=1550,y=950,h=480,lean=-0.5)),("disc",dict(x=1150,y=690,r=26,c=(236,230,214,255))),("disc",dict(x=1250,y=690,r=26,c=(236,230,214,255)))]),
 66:_CAF([("woman",dict(x=500,y=1000,h=640,lean=0.3)),*isaac(1000,1000,660,-0.3),("woman",dict(x=1500,y=1000,h=600,lean=0.1)),lt("MORE REPORTED BY WOMEN, YOUNGER ADULTS",150,44,CG)],-10),
 67:_CAF([R(900,720,1500,740,WOOD),R(950,740,970,980,WOOD),*isit(1100,950,500,0.7),("laptop",dict(x=1150,y=720,w=300,lines=2)),lt("MORE OFTEN WHEN ALONE",150,48,CG)],10),
 68:_CAF([R(500,720,900,740,WOOD),R(520,740,540,980,WOOD),*isit(450,950,480,0.5),R(1200,720,1600,740,WOOD),R(1220,740,1240,980,WOOD),("woman",dict(pose="sit",x=1150,y=950,h=460,lean=-0.4)),*isaac(1750,1000,600,0.0),lt("NOT UNIQUE TO MEN",150,50,CG)],-10),
 69:K(WARM,[*chairb(1500),*jon(450,0.6,True)],[*tt(800,"down"),*sleeve(1300,TOP)],10,0.1),
 70:sc(WARM,KIT,[*isaac(700,1000,660,0.3),("woman",dict(x=1150,y=1000,h=620,lean=-0.3)),R(1400,700,1800,720,WOOD),*stack(1450,2)],10,0.1),
 98:sc(WARM,KIT,[*isaac(800,1000,660,0.3),R(1300,700,1700,720,WOOD),*stack(1350,2),*stack(1560,2,1),*chairb(500)],10,0.1),
 99:sc(WARM,KIT,[*fridge(1500,420,list_=False,note=True),*jstand(1100,660,0.4),("clock",dict(x=300,y=380,r=105,hh=8,mm=5))],10,0.1),
 100:sc(WARM,KIT,[*fridge(1350,420,list_=False,note=True),*jstand(1000,660,0.5)],-10,0.1),
 101:sc(WARM,KIT,[*chairb(1300),*jstand(900,660,0.3),*stack(500,3),*stack(700,2,1)],10,0.1),
 102:sc(WARM,KIT,[*fridge(1400,420,list_=True,note=True,y0=120),*jstand(950,660,0.1),*chairb(500)],-10,0.1),
 103:sc(WARM,KIT,[*chairb(1200),*jstand(800,660,0.4),*stack(500,3)],10,0.1),
 104:K(WARM,[*chairb(1500),*jstand(700,660,0.2),*clock(300,380,8,12)],[*tt(1000,"up"),*sleeve(1400,TOP)],10,0.1),
 105:K(WARM,[*chairb(1500),*jstand(700,660,0.1)],[*tt(1000,"up")],-10,0.1),
 106:K(WARM,[*chairb(1500),*jon(450,0.5)],[*tt(800,"up"),*sleeve(1300,TOP)],10,0.1),
}
SCENES=[(k,(_NEW[k] if k in _NEW else v)) for k,v in SCENES]
SCENES=sorted(SCENES,key=lambda x:x[0])
