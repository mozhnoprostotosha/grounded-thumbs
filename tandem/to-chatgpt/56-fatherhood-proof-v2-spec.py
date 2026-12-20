import importlib.util,sys
sys.path.insert(0,'/mnt/project-files/youtube/dark-src3')
_s=importlib.util.spec_from_file_location('p1','/mnt/project-files/youtube/dark-src3/specs/78proof.py');m=importlib.util.module_from_spec(_s);_s.loader.exec_module(m)
g={k:v for k,v in m.__dict__.items() if not k.startswith('__')}
globals().update({k:v for k,v in g.items() if k not in('STILLS','ANIM','SCENES')})
SK=(150,110,90,255);LI=(176,160,130,255)
def L(pts,w,c): return ("line",dict(pts=pts,w=w,c=c))
# --- upstairs nursery: infant on back, flat firm crib, nothing in it
def nursery():
    o=[R(1100,300,1500,560,(70,90,120,255)),R(1090,290,1510,306,(40,40,50,255)),R(1090,554,1510,570,(40,40,50,255))]  # window
    o+=[R(300,700,1000,720,(210,200,180,255)),R(300,500,320,980,(210,200,180,255)),R(980,500,1000,980,(210,200,180,255))]  # crib rails
    o+=[R(300,760,1000,780,(150,150,160,255)),R(320,740,980,760,(200,200,210,255))]   # flat firm mattress
    o+=[R(560,720,720,740,(236,230,214,255)),("disc",dict(x=770,y=724,r=24,c=BABY))]   # infant lying on its back
    for k in range(6): o+=[R(330+k*115,520,336+k*115,700,(210,200,180,255))]
    return o
# --- baby cradled in both arms
def cradle(x,y): # x,y = chest centre of standing woman figure
    return [R(x-10,y-5,x+140,y+60,(200,180,160,255)),("disc",dict(x=x-30,y=y+25,r=30,c=BABY)),
            L(((x-40,y-110),(x+10,y+60),(x+110,y+70)),20,(90,70,64,255)),
            L(((x-20,y-120),(x+60,y-10),(x+100,y+30)),18,(60,46,42,255))]
def player(x,pose=0): return [("man",dict(x=x,y=880,h=150,lean=0.3*pose,col=(200,90,70,255) if x%2 else (80,120,190,255)))]
def goal(x): return [L(((x,880),(x,740),(x+150,740),(x+150,880)),8,(236,230,214,255))]
STILLS=[
 (0,sc(NIGHT,KIT,[*table(300,900,760),R(560,690,610,760,(236,230,214,255)),R(572,660,598,690,(200,170,120,255)),*jstand(1100,660,0.3),*guitar(1300,600,True),R(150,300,420,420,(40,46,60,255)),("text",dict(s="BABY UPSTAIRS",x=285,y=360,px=30,c=PAPER)),lt("3:12 A.M. · FICTIONAL STORY",150,44,GR)],10,0.1)),
 (1,sc(WARM,["room",dict(floor=980,seed=183)],[*nursery(),lt("UPSTAIRS: BABY ON HIS BACK, FLAT CRIB, NOTHING ELSE IN IT",150,40,GR)],10,0.1)),
 (2,sc(DUSK,["room",dict(floor=980,seed=180)],[("door",dict(x=800,y=980,h=640,w=300,open=0.8,light=True)),*jstand(1150,660,0.3),R(1110,660,1190,760,(50,60,90,255)),("woman",dict(x=1500,y=1000,h=620,lean=-0.3)),*cradle(1440,700),lt("PROTECTED HOUR: THURSDAY",150,44,GR)],10,0.1)),
 (3,sc(CAFE,["room",dict(floor=980,seed=181)],[R(0,700,2000,930,(70,86,60,255)),R(0,930,2000,980,(176,160,130,255)),R(1000,860,1900,880,(90,120,70,255)),*goal(1650),("disc",dict(x=1300,y=900,r=14,c=(236,230,214,255))),*player(1100,0),*player(1220,1),*player(1450,-1),*jstand(330,640,0.2),R(520,860,670,925,(60,66,82,255)),R(540,800,650,860,(70,76,92,255)),L(((540,830),(470,790),(432,800)),10,DARK),("disc",dict(x=552,y=952,r=26,c=DARK)),("disc",dict(x=650,y=952,r=26,c=DARK)),("disc",dict(x=432,y=798,r=14,c=SK)),lt("SATURDAY PARK: HAND ON THE HANDLE, STROLLER ON THE PATH",150,38,GR)],-10,0.1)),
 (4,sc(WARM,KIT,[*form(500,320,700,420,"THIS WEEK",4),R(560,520,680,580,(200,90,70,255)),R(860,520,980,580,(90,130,170,255)),("text",dict(s="DANIEL THU",x=620,y=550,px=24,c=PAPER)),("text",dict(s="PRIYA SAT",x=920,y=550,px=24,c=PAPER)),*jstand(1400,660,0.3),("woman",dict(x=1700,y=1000,h=620,lean=-0.3))],10,0.1)),
]
def gtr(x,y,fx,sy):
    # guitar across lap (x,y = lower bout centre); neck rises to the right; fx in 0..1 fret position, sy strum offset
    nx0,ny0=x+190,y-30; nx1,ny1=x+560,y-150
    o=[("disc",dict(x=x,y=y,r=100,c=(150,96,56,255))),("disc",dict(x=x+115,y=y-22,r=72,c=(150,96,56,255))),
       ("disc",dict(x=x+5,y=y+5,r=26,c=(40,26,20,255))),
       L(((nx0,ny0),(nx1,ny1)),24,(120,80,50,255)),R(nx1-6,ny1-34,nx1+74,ny1+14,(70,50,40,255)),
       L(((nx0,ny0-2),(nx1,ny1-2)),3,(225,225,215,255))]
    hx=nx0+fx*(nx1-nx0);hy=ny0+fx*(ny1-ny0)
    o+=[L(((x-190,y-160),(x+40,y-210),(hx,hy-14)),22,SK),("disc",dict(x=hx,y=hy-14,r=22,c=SK))]
    o+=[L(((x-190,y-160),(x-110,y-40),(x+10,y-60+sy)),24,LI),("disc",dict(x=x+10,y=y-60+sy,r=21,c=LI))]
    return o
def gscene(fx,sy,extra=(),note="A MONTH LATER"):
    return sc(NIGHT,KIT,[R(300,900,1000,950,(86,60,56,255)),R(300,700,330,950,(70,48,44,255)),*isit(520,950,520,0.5),*gtr(700,850,fx,sy),*extra,lt(note,150,44,GR)],10,0.1)
DOOR=[("door",dict(x=1600,y=980,h=640,w=260,open=0.8,light=True))]
STILLS.append((5,gscene(0.25,0)))
ANIM=[(0,sc(NIGHT,KIT,[*jstand(900,660,0.3),*guitar(1300,600,True),lt("3:12 A.M.",150,44,GR)],10,0.1)),
 (1,sc(NIGHT,KIT,[*jstand(1150,660,0.4),*guitar(1300,600,True),lt("HE OPENS THE CASE",150,44,GR)],10,0.1)),
 (2,gscene(0.2,-20,DOOR)),
 (3,gscene(0.7,30,DOOR)),
 (4,gscene(0.45,-10,[*DOOR,("woman",dict(x=1500,y=1000,h=620,lean=-0.2))],"PRIYA LISTENS"))]
SCENES=STILLS
