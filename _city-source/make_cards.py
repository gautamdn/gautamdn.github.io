from PIL import Image, ImageDraw, ImageFont
import math
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "assets" / "gautam-city"
OUT.mkdir(parents=True, exist_ok=True)
W,H=1200,630
def f(size,bold=False):
    name='/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf'
    return ImageFont.truetype(name,size)
def text(d,xy,s,size,color='#eaf6f0',bold=False):
    d.text(xy,s,font=f(size,bold),fill=color)
im=Image.new('RGB',(W,H),'#122b32');d=ImageDraw.Draw(im)
# stylized original block iconography consistent with the city palette
d.rectangle((0,0,W,8),fill='#8fead1')
text(d,(65,82),'GAUTAM CITY',22,'#8fead1',True)
text(d,(65,143),'I lead AI.',68,bold=True);text(d,(65,225),'I still build.',68,bold=True)
text(d,(68,335),'A city of experiments,',30,'#b2d7cd')
text(d,(68,376),'research and playful systems.',30,'#b2d7cd')
text(d,(68,521),'gautamdn.github.io',24,'#8fead1',True)
def iso(x,y,z):return (830+(x-z)*24,385+(x+z)*12-y*25)
def cube(x,z,w,h,dep,cs):
    a,b,c,e=[iso(xx,h,zz) for xx,zz in [(x,z),(x+w,z),(x+w,z+dep),(x,z+dep)]]
    b2,c2,e2=[iso(xx,0,zz) for xx,zz in [(x+w,z),(x+w,z+dep),(x,z+dep)]]
    d.polygon([a,b,c,e],fill=cs[0]);d.polygon([e,c,c2,e2],fill=cs[1]);d.polygon([b,c,c2,b2],fill=cs[2])
    for i in range(1,int(h)+1):
      yy=h-i*.8
      if yy<.3:continue
      for xx in range(1,int(w*2)):
        x0=x+xx*.45
        if x0+.22>x+w:continue
        d.polygon([iso(x0,yy,z+dep+.015),iso(x0+.25,yy,z+dep+.015),iso(x0+.25,yy-.28,z+dep+.015),iso(x0,yy-.28,z+dep+.015)],fill='#accfc4')
d.polygon([iso(-6,-.3,-6),iso(6,-.3,-6),iso(6,-.3,6),iso(-6,-.3,6)],fill='#5b8d83')
blocks=[(-4,-4,3,3.5,3,('#8ccbbb','#4b817d','#376268')),(.5,-4,3,6.5,3,('#97bfd7','#557b99','#3d596d')),(-4,.5,3,3,3,('#e6c890','#b18e59','#9b7348')),(.5,.5,3,2.4,3,('#efb8a6','#bd8072','#a56865'))]
for x,z,w,h,de,cs in blocks:cube(x,z,w,h,de,cs)
im.save(OUT / 'city-card.png',optimize=True)
im=Image.new('RGB',(W,H),'#10262e');d=ImageDraw.Draw(im);d.rectangle((0,0,W,8),fill='#8fead1')
text(d,(64,64),'GAUTAM CITY · AI RESEARCH LAB',22,'#8fead1',True);text(d,(64,115),'When a vowel disappears.',55,bold=True)
text(d,(66,195),'A small source-level experiment in transcript scoring.',27,'#afcec7')
d.rounded_rectangle((70,282,570,470),18,fill='#193d42',outline='#517a74',width=2)
d.rounded_rectangle((630,282,1130,470),18,fill='#193d42',outline='#517a74',width=2)
text(d,(100,299),'ORIGINAL TEXT SCORE',20,'#a8c7c0',True);text(d,(100,340),'100',83,'#eab67c',True)
text(d,(660,299),'PRESERVE VOWEL SIGNS',20,'#a8c7c0',True);text(d,(660,340),'67',83,'#93ecd1',True)
text(d,(70,526),'Synthetic text comparison · Not a speech-model benchmark',23,'#afcec7')
im.save(OUT / 'vowel-card.png',optimize=True)
