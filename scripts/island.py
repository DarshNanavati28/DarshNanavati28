"""Render an original, looping pixel panorama onto an indexed-color canvas."""

import io
import math
import random
from PIL import Image, ImageDraw
from pixels import points

W, H = 480, 178


def ridge(draw, y, color, seed, amplitude, roughness):
    rng = random.Random(seed)
    outline = []
    for x in range(-8, W+12, 4):
        height = math.sin(x/48+seed)*.6 + math.sin(x/18+seed)*.4
        outline.append((x, int(y+height*amplitude+rng.randrange(roughness))))
    draw.polygon(outline + [(W,H),(0,H)], fill=color)


def moai(canvas, x, base, scale):
    rock = Image.new('RGBA', (43,65))
    d = ImageDraw.Draw(rock)
    outline = [(5,64),(8,57),(15,54),(17,45),(10,43),(8,40),(8,33),(4,32),
               (4,29),(9,19),(6,18),(8,11),(12,7),(14,2),(29,0),(36,3),
               (38,9),(36,32),(31,44),(31,53),(38,57),(41,64)]
    d.polygon(outline,fill='#302e48')
    d.polygon([(8,16),(11,9),(16,4),(28,3),(31,7),(26,15),(25,22),(18,24),(18,17)],fill='#ab898a')
    d.polygon([(15,4),(28,2),(30,4),(16,7),(12,13),(9,14)],fill='#ecc29d')
    d.polygon([(9,18),(20,17),(20,20),(14,23),(11,30),(6,31),(6,29)],fill='#ce9c82')
    d.polygon([(14,22),(19,20),(18,24),(14,25)],fill='#443a52')
    d.polygon([(10,32),(18,31),(21,28),(20,36),(16,39),(10,38)],fill='#9c7d83')
    d.line([(10,35),(17,35)],fill='#40374c')
    d.polygon([(10,40),(20,39),(26,32),(24,42),(18,45),(12,43)],fill='#786879')
    d.polygon([(29,10),(33,12),(32,23),(28,27)],fill='#64566d')
    d.line([(29,18),(31,15),(30,22)],fill='#392f4e')
    d.polygon([(18,46),(24,43),(25,52),(32,58),(18,55),(9,61),(10,57),(16,54)],fill='#716478')
    rock = rock.resize((round(43*scale), round(65*scale)), Image.Resampling.NEAREST)
    canvas.paste(rock,(x,base-rock.height),rock)


def title(draw, name):
    words = name.upper().split(maxsplit=1)
    for row, word in enumerate(words):
        size = min(4, max(1, 268//max(1,6*len(word))))
        for dx,dy,color in [(2,3,'#322742'),(0,0,'#fff1ca' if row==0 else '#ffce84')]:
            for x,y in points(word):
                left=18+x*size+dx
                top=24+row*35+y*size+dy
                draw.rectangle((left,top,left+size-1,top+size-1),fill=color)


def landscape(name):
    im = Image.new('RGB',(W,H))
    d = ImageDraw.Draw(im)
    rng=random.Random(729)
    bands=[(0,'#17263e'),(16,'#28324e'),(32,'#393957'),(48,'#504162'),
           (62,'#6c4e6c'),(76,'#915f77'),(88,'#b97a81'),(98,'#e49e86')]
    for y,color in bands:
        d.rectangle((0,y,W,H),fill=color)
    for _ in range(68):
        x,y=rng.randrange(W),rng.randrange(2,74)
        d.point((x,y),fill=rng.choice(['#beb0b0','#7c8092','#9d899b']))
    for x,y in [(232,15),(285,43),(461,16),(109,11)]:
        d.line((x-2,y,x+2,y),fill='#c9bcc1')
        d.line((x,y-2,x,y+2),fill='#f4d5ac')
    d.ellipse((295,37,356,98),fill='#ffc889')
    for y,x1,x2 in [(72,294,358),(79,294,356),(85,299,354),(92,305,346)]:
        d.rectangle((x1,y,x2,y+1),fill='#cb8e84')
    for x,y,length in [(220,55,30),(260,59,48),(350,52,41),(414,64,37),(141,93,32)]:
        d.rectangle((x,y,x+length,y+1),fill='#ab7581')
        d.rectangle((x+8,y-2,x+length-7,y-1),fill='#ab7581')
    ridge(d,103,'#665a77',6,8,2)
    ridge(d,109,'#484960',3,6,2)
    d.rectangle((0,111,W,H),fill='#4c858b')
    for y,color in [(114,'#588f91'),(119,'#487d85'),(125,'#386574'),(133,'#315562')]:
        d.rectangle((0,y,W,H),fill=color)
    for _ in range(240):
        y=rng.randint(111,141)
        x=rng.randrange(W)
        ink=rng.choice(['#88b3a7','#619695','#6ea8a1'])
        if abs(x-325)<(y-100)*1.6: ink=rng.choice(['#e8ad8c','#e4c29c'])
        d.line((x,y,x+rng.randrange(2,14),y),fill=ink)
    # The headland descends into the sea on the left.
    d.polygon([(205,141),(241,132),(258,132),(276,122),(292,121),(306,113),
               (340,110),(357,103),(388,101),(407,97),(445,96),(479,90),(480,178),(205,178)],fill='#384d58')
    d.polygon([(231,136),(275,122),(300,119),(311,113),(342,110),(362,103),
               (409,99),(447,96),(479,90),(480,97),(444,103),(389,109),(345,116),(279,131)],fill='#779584')
    for _ in range(200):
        x=rng.randrange(241,480)
        y=rng.randrange(91,144)
        if im.getpixel((x,y))==(56,77,88):
            d.line((x,y,x+rng.randrange(1,6),y-1),fill=rng.choice(['#445d63','#425962','#334850']))
    for x,y,s in [(288,120,.29),(318,115,.42),(347,112,.63),(391,108,1.38)]:
        moai(im,x,y,s)
    ridge(d,143,'#293d48',8,7,2)
    ridge(d,149,'#587c6a',7,3,2)
    ridge(d,154,'#a39c74',1,2,2)
    d.rectangle((0,156,W,162),fill='#c8af84')
    for _ in range(192):
        x,y=rng.randrange(W),rng.randint(156,162)
        d.line((x,y,x+rng.randrange(1,4),y),fill=rng.choice(['#b8a17f','#ddbf8c']))
    ridge(d,164,'#466455',2,2,2)
    ridge(d,169,'#243c43',4,3,2)
    for _ in range(111):
        x,y=rng.randrange(W),rng.randrange(167,180)
        d.line((x,y,x-2,y-4),fill='#324f4b')
        d.line((x,y,x+3,y-6),fill='#324f4b')
    for x,y in [(17,174),(53,169),(93,177),(189,172),(226,171),(361,169),(432,174),(459,171)]:
        for i in range(5):
            px=x+rng.randrange(-5,6)
            py=y-rng.randrange(3,10)
            d.line((x,y,px,py),fill='#698d71')
            d.rectangle((px-1,py-1,px+1,py),fill=rng.choice(['#d9ab85','#dcbe90','#aab491']))
    title(d,name)
    return im


def walker(frame):
    im=Image.new('RGBA',(18,25))
    d=ImageDraw.Draw(im)
    ink='#182e3c'
    swing=((-3,3),(-1,1),(3,-3),(1,-1))[frame%4]
    for foot,x,color in [(swing[0],8,'#253849'),(swing[1],10,'#354b57')]:
        d.line([(x,16),(x+foot,20),(x+foot,22)],fill=color,width=3)
        d.rectangle((x+foot-1,22,x+foot+2,23),fill=ink)
        d.point((x+foot+2,23),fill='#f1d3a3')
    bob=frame%2
    def box(x,y,r,b,c): d.rectangle((x,y+bob,r,b+bob),fill=c)
    box(6,1,11,3,ink);box(5,2,12,5,ink);box(6,2,11,3,'#ed8056')
    box(5,4,14,4,'#ffbc72');box(7,5,12,9,'#e4aa82');box(6,5,8,7,'#644548')
    box(12,6,12,6,ink);box(12,7,13,7,'#e4aa82');box(8,9,10,10,'#b57962')
    box(6,10,11,16,ink);box(7,10,10,15,'#55aa9a');box(8,10,11,11,'#f2c176')
    box(3,10,6,16,ink);box(3,11,5,14,'#dc704c');box(3,12,5,12,'#ffc27c')
    dx=round(swing[0]/2)
    d.line([(10,12+bob),(10+dx,15+bob),(11+dx,16+bob)],fill='#f4bd91',width=2)
    return im


def render(name):
    base=landscape(name)
    still=None
    frames=[]
    sprites=[walker(i).resize((24,33),Image.Resampling.NEAREST) for i in range(4)]
    for t in range(128):
        im=base.copy()
        d=ImageDraw.Draw(im)
        # Start in view. Both ends of the loop meet at the same stride.
        x=(t*4+148)%512-16
        d.ellipse((x+5,157,x+21,160),fill='#887a62')
        im.paste(sprites[t%4],(x,128),sprites[t%4])
        for i in range(6):
            bx=225+i*14+(t//8)%4
            by=32+int(3*math.sin(i*1.4))
            wing=1 if (t//4+i)%2 else -1
            d.line([(bx-2,by-wing),(bx,by),(bx+2,by-wing)],fill='#dcc5af')
        for i in range(19):
            wx=(i*69+t//4)%W
            wy=114+(i*7)%22
            if wx<225 or wy<115 and wx<300:
                d.line((wx,wy,wx+3+i%5,wy),fill='#aacaaf')
        im=im.resize((W*2,H*2),Image.Resampling.NEAREST)
        if t==0:
            still=io.BytesIO()
            im.save(still,'PNG')
            palette=im.quantize(colors=192,method=Image.Quantize.MEDIANCUT)
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
    gif=io.BytesIO()
    frames[0].save(gif,'GIF',save_all=True,append_images=frames[1:],loop=0,
                   duration=100,disposal=1,optimize=True)
    return gif.getvalue(),still.getvalue()
