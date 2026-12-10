import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
F='/mnt/project-files/her-own-ground/pipeline/Anton.ttf'
def frame(mp4,t,out):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',mp4,'-frames:v','1',out],check=True)
def make(mp4,t,big,small,out):
    tmp='/tmp/w/fr/_f.png'; frame(mp4,t,tmp)
    im=Image.open(tmp).convert('RGB'); W,H=im.size
    im=im.crop((0,0,W,int(H*0.74)))  # drop burned subtitles
    w,h=im.size; s=max(1280/w,720/h); im=im.resize((int(w*s)+1,int(h*s)+1),Image.LANCZOS)
    x=(im.width-1280)//2+int(im.width*0.12) if im.width>1280 else 0
    x=min(x,im.width-1280); im=im.crop((x,0,x+1280,720))
    im=ImageEnhance.Brightness(im).enhance(1.7)
    # left dark gradient
    g=Image.new('L',(1280,720)); gd=ImageDraw.Draw(g)
    for i in range(1280): gd.line([(i,0),(i,720)],fill=int(235*max(0,1-i/900)))
    dark=Image.new('RGB',(1280,720),(18,6,16)); im=Image.composite(dark,im,g)
    d=ImageDraw.Draw(im)
    def fit(txt,maxw,size):
        while size>40:
            f=ImageFont.truetype(F,size)
            if d.textlength(txt,font=f)<=maxw: return f
            size-=4
        return ImageFont.truetype(F,size)
    lines=big.split('|')
    y=90
    for ln in lines:
        f=fit(ln,720,190); d.text((60,y),ln,font=f,fill='white',stroke_width=6,stroke_fill=(20,5,15)); y+=f.getbbox(ln)[3]+18
    f2=fit(small,720,96); d.text((62,y+10),small,font=f2,fill=(255,214,0),stroke_width=5,stroke_fill=(20,5,15))
    # pink accent bar
    d.rectangle((60,60,200,72),fill=(244,90,150))
    im.save(out,quality=92)
if __name__=='__main__':
    make(*sys.argv[1:3],sys.argv[3],sys.argv[4],sys.argv[5])
