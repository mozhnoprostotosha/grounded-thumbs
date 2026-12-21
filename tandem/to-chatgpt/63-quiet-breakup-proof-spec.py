import importlib.util,sys
sys.path.insert(0,'/mnt/project-files/youtube/dark-src3')
def _ld(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
_a=_ld('m78x','/mnt/project-files/youtube/dark-src3/specs/78.py')
g={k:v for k,v in _a.__dict__.items() if not k.startswith('_')}
globals().update({k:v for k,v in g.items() if k not in('SCENES','CATS','E','LED','put','STILLS','ANIM')})
BOX=(176,140,96,255);BOXD=(140,108,70,255);TEA=(90,140,90,255)
def box(x,y,w=200,h=150): return [R(x,y,x+w,y+h,BOX),R(x,y,x+w,y+16,BOXD),R(x+w//2-8,y,x+w//2+8,y+h,(210,190,150,255))]
def elev(op=0.0):
    o=[R(500,150,1500,980,(150,154,160,255)),R(520,170,1480,960,(176,180,186,255))]
    o+=[R(520,170,1000-int(470*op),960,(120,124,132,255)),R(1000+int(470*op),170,1480,960,(120,124,132,255))]
    o+=[R(1530,420,1580,560,(60,64,72,255)),("disc",dict(x=1555,y=470,r=10,c=(235,200,120,255)))]
    return o
def keyring(x,y,keys): 
    o=[("disc",dict(x=x,y=y,r=38,c=(160,160,170,255))),("disc",dict(x=x,y=y,r=26,c=(40,40,48,255)))]
    for i,(c,l) in enumerate(keys): o+=[R(x-14+i*40-20,y+30,x+14+i*40-20,y+30+l,c),("disc",dict(x=x+i*40-20,y=y+30,r=22,c=c))]
    return o
def shelf(items):
    o=[R(300,300,1700,330,WOOD),R(300,620,1700,650,WOOD),R(280,300,300,980,WOOD),R(1700,300,1720,980,WOOD)]
    for i in range(7): o+=[R(360+i*190,200,500+i*190,300,(200,190,160,255)),R(380+i*190,520,480+i*190,620,(170,150,120,255))]
    for x in items: o+=[R(x,470,x+130,620,TEA),R(x+10,500,x+120,560,(236,230,214,255)),("text",dict(s="GREEN TEA",x=x+65,y=530,px=18,c=DARK))]
    return o
def drum(a):
    o=[R(500,200,1500,900,(190,196,200,255)),("disc",dict(x=1000,y=520,r=260,c=(90,96,104,255))),("disc",dict(x=1000,y=520,r=230,c=(30,34,44,255)))]
    import math
    for k in range(3): 
        ang=a+k*2.1;o+=[("disc",dict(x=1000+150*math.cos(ang),y=520+150*math.sin(ang),r=48,c=[(200,90,70,255),(90,130,170,255),(236,230,214,255)][k]))]
    return o
STILLS=[
 (0,sc(DUSK,["room",dict(floor=980,seed=400)],[*elev(0.6),*jstand(1200,660,0.2),*box(1000,780),R(1130,860,1190,890,(180,180,190,255)),*keyring(1160,780,[((200,200,100,255),90)]),lt("HE SAYS: I'M FINE · FICTIONAL STORY",150,44,GR)],10,0.1)),
 (1,sc(WARM,["room",dict(floor=980,seed=401)],[*shelf([700,860]),*jstand(1350,640,0.3),R(1230,600,1300,640,SK),lt("TWO BOXES OF HER TEA, HE PUTS ONE BACK",150,44,GR)],-10,0.1)),
 (2,sc(NIGHT,["room",dict(floor=980,seed=402)],[*drum(0.6),R(560,880,1440,900,WOOD),*isit(1600,950,480,0.5),lt("LAUNDROMAT: THE SONG COMES ON",150,44,GR)],10,0.1)),
 (3,sc(WARM,["room",dict(floor=980,seed=403)],[R(300,520,1300,560,(200,90,70,255)),R(320,560,340,980,WOOD),R(1260,560,1280,980,WOOD),R(400,420,560,520,(230,150,60,255)),R(600,430,760,520,(230,150,60,255)),R(800,440,950,520,(190,60,50,255)),*jstand(1500,640,0.2),R(1380,600,1420,640,SK),lt("SATURDAY MARKET: ONE BAG OF ORANGES",150,44,GR)],10,0.1)),
 (4,sc(NIGHT,["wall",{}],[*keyring(700,500,[((200,200,100,255),150),((120,120,130,255),120)]),*keyring(1300,500,[((200,200,100,255),150),((120,120,130,255),120),((90,150,200,255),150)]),("text",dict(s="BEFORE",x=700,y=800,px=40,c=PAPER)),("text",dict(s="AFTER: A NEW KEY",x=1300,y=800,px=40,c=PAPER)),lt("ONE OLD KEY, ONE NEW KEY",150,44,GR)],10,0.1)),
]
ANIM=[(0,sc(WARM,["room",dict(floor=980,seed=401)],[*shelf([700,860]),*jstand(1350,640,0.3),R(1230,600,1300,640,SK),lt("TWO BOXES OF TEA ON THE SHELF",150,44,GR)],-10,0.1)),
 (1,sc(WARM,["room",dict(floor=980,seed=401)],[*shelf([]),*jstand(1250,640,0.5),R(1060,470,1190,620,TEA),R(1100,490,1230,640,TEA),R(1070,600,1150,640,SK),lt("HE TAKES BOTH",150,44,GR)],-10,0.1)),
 (2,sc(WARM,["room",dict(floor=980,seed=401)],[*shelf([700]),*jstand(1250,640,0.4),R(1090,430,1220,580,TEA),R(1070,580,1130,620,SK),lt("ONE GOES BACK ON THE SHELF",150,44,GR)],-10,0.1)),
 (3,sc(WARM,["room",dict(floor=980,seed=401)],[*shelf([700]),*jstand(1350,640,0.2),R(1130,760,1350,880,(120,124,132,255)),R(1170,720,1260,760,TEA),lt("ONE BOX IN THE CART",150,44,GR)],-10,0.1)),
 (4,sc(DUSK,["room",dict(floor=980,seed=400)],[*elev(0.6),*jstand(1200,660,0.2),*box(1000,780),*keyring(1160,780,[((200,200,100,255),90),((90,150,200,255),90)]),lt("BOX AND KEY, THE ELEVATOR OPENS",150,44,GR)],10,0.1))]
SCENES=STILLS
