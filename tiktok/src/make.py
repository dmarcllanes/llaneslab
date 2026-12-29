"""TikTok profile backgrounds, 1920x1080, for the apps. Run: python3 make.py
Mascots stay within x 420-1500 and y 156-924 so square and 2.5:1 centre crops keep them.
The first, simpler Kalamooo version is in the kalamooo repo (marketing/tiktok)."""
import pathlib, random, subprocess
from PIL import Image, ImageDraw, ImageFilter
here = pathlib.Path(__file__).resolve().parent
dev = here.parents[2]
CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

def star(x, y, s, c): return f'<path transform="translate({x} {y}) scale({s})" d="M0-20Q3-3 20 0Q3 3 0 20Q-3 3-20 0Q-3-3 0-20Z" fill="{c}"/>'
def grad(i, a, b): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def glow(i, c, o=1): return f'<radialGradient id="{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
def shadow(x, y, rx, c='#000', o=.3): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="16" fill="{c}" opacity="{o}" filter="url(#b)"/>'
BLUR = '<filter id="b" x="-30%" y="-150%" width="160%" height="400%"><feGaussianBlur stdDeviation="9"/></filter>'
def desk(top1, top2, f1, f2, line):
    ls = ''.join(f'<path d="M{x} 925V1080" stroke="{line}" stroke-width="4" opacity=".5"/>' for x in range(120, 1920, 120))
    return (f'<defs>{grad("dt",top1,top2)}{grad("df",f1,f2)}</defs><rect y="905" width="1920" height="175" fill="url(#df)"/>{ls}'
            f'<rect y="905" width="1920" height="28" fill="{line}" opacity=".5"/><rect y="838" width="1920" height="72" fill="url(#dt)"/>'
            f'<rect y="838" width="1920" height="7" fill="#fff" opacity=".4"/>')

def kalamooo():
    cloud = lambda x, y, k: f'<g transform="translate({x} {y}) scale({k})" fill="#fff" opacity=".92"><rect y="40" width="240" height="60" rx="30"/><circle cx="85" cy="45" r="45"/><circle cx="150" cy="35" r="58"/></g>'
    # far street: soft row of buildings
    far = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{850-y}" rx="10" fill="{c}"/>' + ''.join(f'<rect x="{x+24+i*52}" y="{y+34+j*70}" width="28" height="38" rx="5" fill="#fff" opacity=".45"/>' for i in range((w-30)//52) for j in range(3))
        for x, y, w, c in ((-20,520,170,'#A9DCD3'),(850,560,190,'#B4E2D4'),(1030,500,200,'#A3D9D0'),(1225,570,190,'#B4E2D4'),(1410,470,210,'#A3D9D0'),(1615,550,170,'#B4E2D4'),(1780,490,180,'#A9DCD3')))
    tree = lambda x, k: f'<g transform="translate({x} 850) scale({k})"><rect x="-13" y="-130" width="26" height="135" rx="8" fill="#9A6235"/><circle cy="-210" r="88" fill="#3FA64B"/><circle cx="-58" cy="-165" r="62" fill="#35953F"/><circle cx="60" cy="-168" r="66" fill="#4DB656"/><circle cx="-25" cy="-240" r="34" fill="#6CCB6A" opacity=".7"/></g>'
    # shop, x 120-850
    n, w = 8, 780/8
    awn = ''.join(f'<path d="M{95+i*w} 372H{95+(i+1)*w}V480a{w/2} {w/2} 0 0 1-{w} 0Z" fill="url(#{"ag" if i%2==0 else "ac"})"/>' for i in range(n))
    jar = lambda x, y, w, h, c, lid: f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="8" fill="{c}"/><rect x="{x+w*.15}" y="{y-h*.62}" width="{w*.7}" height="{h*.3}" rx="3" fill="#fff" opacity=".85"/><rect x="{x+w*.2}" y="{y-h-11}" width="{w*.6}" height="13" rx="4" fill="{lid}"/>'
    goods = ''.join(jar(464+i*56, 650, 42, h, c, l) for i, (h, c, l) in enumerate([(58,'#F0B429','#8A5A12'),(72,'#E2572B','#7C2410'),(50,'#34A853','#14532D'),(68,'#3B9AE0','#1D4F80'),(56,'#F0B429','#8A5A12'),(74,'#E2572B','#7C2410')]))
    goods += ''.join(jar(464+i*56, 752, 42, h, c, l) for i, (h, c, l) in enumerate([(70,'#3B9AE0','#1D4F80'),(54,'#34A853','#14532D'),(72,'#F0B429','#8A5A12'),(52,'#E2572B','#7C2410'),(70,'#34A853','#14532D'),(58,'#3B9AE0','#1D4F80')]))
    def crate(x, c, c2):
        fruit = ''.join(f'<circle cx="{x+24+i*31}" cy="{808-(i%2)*9}" r="21" fill="{c if i%2 else c2}"/><circle cx="{x+18+i*31}" cy="{800-(i%2)*9}" r="5" fill="#fff" opacity=".5"/>' for i in range(5))
        return fruit + f'<rect x="{x}" y="812" width="172" height="76" rx="8" fill="#C98645"/><rect x="{x}" y="834" width="172" height="5" fill="#8F5823"/><rect x="{x}" y="860" width="172" height="5" fill="#8F5823"/>'
    shop = (shadow(480,888,420,'#14532D',.4) + '<rect x="130" y="290" width="710" height="596" rx="14" fill="#FFF3D9"/><rect x="130" y="800" width="710" height="86" fill="#1B7A3B"/>'
        '<rect x="112" y="262" width="746" height="46" rx="14" fill="#146432"/><rect x="130" y="308" width="710" height="66" fill="#1B7A3B"/>'
        '<rect x="196" y="520" width="172" height="366" rx="12" fill="#146432"/><rect x="216" y="542" width="132" height="200" rx="10" fill="url(#gl)"/><path d="M226 700L330 552" stroke="#fff" stroke-width="13" opacity=".4"/><circle cx="336" cy="778" r="10" fill="#F0B429"/>'
        '<path d="M282 560L236 598M282 560L328 598" stroke="#6B3F1D" stroke-width="4"/><rect x="222" y="596" width="120" height="56" rx="12" fill="#fff"/><rect x="227" y="601" width="110" height="46" rx="9" fill="#E2572B"/><text x="282" y="635" text-anchor="middle" font-family="Avenir Next" font-weight="900" font-size="30" fill="#fff">OPEN</text>'
        '<rect x="432" y="530" width="372" height="244" rx="14" fill="#146432"/><rect x="446" y="544" width="344" height="216" rx="8" fill="url(#gl)"/><rect x="446" y="650" width="344" height="10" fill="#C98645"/><rect x="446" y="752" width="344" height="10" fill="#C98645"/>'
        f'{goods}<path d="M470 752L590 544H640L520 752Z" fill="#fff" opacity=".2"/><rect x="420" y="770" width="396" height="18" rx="6" fill="#C98645"/>'
        f'<rect x="130" y="470" width="710" height="62" fill="#14532D" opacity=".16"/>{awn}{crate(440,"#E23B2E","#F2594B")}{crate(632,"#F6A623","#FFC04D")}')
    ground = ('<rect y="850" width="1920" height="230" fill="url(#pv)"/><rect y="850" width="1920" height="8" fill="#fff" opacity=".7"/>'
        + ''.join(f'<path d="M{960+(i-8)*150} 858L{960+(i-8)*215} 965" stroke="#C9B98F" stroke-width="4"/>' for i in range(17))
        + '<rect y="965" width="1920" height="22" fill="#D8C79C"/><rect y="987" width="1920" height="93" fill="#1B7A3B"/>' + ''.join(f'<rect x="{x}" y="1026" width="120" height="12" rx="6" fill="#fff" opacity=".75"/>' for x in range(40,1920,230)))
    back = (f'<defs>{grad("w","#5CC3F2","#E3F8EE")}{glow("g","#FFFBE0")}{grad("ag","#146432","#2FA04A")}{grad("ac","#E9DFC6","#FFFDF4")}{grad("gl","#D9F4FF","#A7DDF2")}{grad("pv","#F6EAC9","#E9D9AE")}</defs>'
        f'<rect width="1920" height="1080" fill="url(#w)"/><circle cx="1210" cy="540" r="560" fill="url(#g)"/><circle cx="1210" cy="530" r="330" fill="#FFE27A" opacity=".75"/><circle cx="1210" cy="530" r="280" fill="#FFF0AE"/>'
        + cloud(880,200,.8)+cloud(1560,230,1.1)+cloud(240,90,1)+cloud(1290,70,.75) + far + tree(1610,1)+tree(1800,1.25)+tree(40,1) + ground + shop
        + star(930,420,1.3,'#F0B429')+star(1545,440,1.2,'#FFFFFF'))
    return back + shadow(1215,884,165,'#5A4312',.5), '', dict(src='kalamooo/assets/brandingV2/main.png', x=975, w=490, bottom=888, behind=False, unshadow=True)

def folingoo():
    def bubble(x, y, w, h, c, body, left=True, o=1):
        t = f'M{x+50} {y+h-4}l-18 46 62-46Z' if left else f'M{x+w-50} {y+h-4}l18 46-62-46Z'
        return f'<g opacity="{o}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="38" fill="{c}"/><path d="{t}" fill="{c}"/>{body}</g>'
    def wave(x, y, c, hs): return ''.join(f'<rect x="{x+i*24}" y="{y-a/2}" width="12" height="{a}" rx="6" fill="{c}"/>' for i, a in enumerate(hs))
    def dots(x, y, c): return ''.join(f'<circle cx="{x+i*42}" cy="{y}" r="12" fill="{c}"/>' for i in range(3))
    foam = ''.join(f'<rect x="{i*120+5}" y="-12" width="110" height="{150 if i%2 else 190}" rx="22" fill="{"#F2383A" if i%2 else "#C9202B"}"/>' for i in range(16))
    back = (f'<defs>{grad("w","#FFF6EE","#FFD3C9")}{glow("g","#fff")}</defs><rect width="1920" height="1080" fill="url(#w)"/>'
        f'<circle cx="1220" cy="560" r="620" fill="url(#g)"/>{foam}'
        + bubble(470,300,330,130,'#1F9E8F',wave(535,365,'#fff',[26,54,82,44,70,30,58,36,20]))
        + bubble(570,530,230,110,'#FFFFFF',dots(643,585,'#F2383A'),False)
        + bubble(110,480,300,120,'#FFFFFF',wave(170,540,'#F2383A',[20,46,66,34,58,28,44,20]))
        + bubble(1600,330,220,110,'#FFB020',dots(1668,385,'#fff'),False)
        + star(900,270,1.2,'#FFB020')+star(1560,560,1.2,'#1F9E8F')+star(400,710,1.1,'#FFB020')+star(1720,660,1,'#F2383A'))
    return back, desk('#E5A56A','#B8713A','#C9202B','#8E1320','#5E0912'), dict(src='folingoo/assets/mascot/speaking.png', x=872, w=600, bottom=842, behind=True)

def otaroo():
    tiles = ''.join(f'<rect x="{x*96+(48 if y%2 else 0)-48}" y="{y*64}" width="92" height="60" rx="8" fill="#fff" opacity="{.5 if (x*3+y*5)%7 else .95}"/>' for y in range(14) for x in range(22))
    def lamp(x, y): return (f'<path d="M{x} 0V{y}" stroke="#7A3A12" stroke-width="6"/><circle cx="{x}" cy="{y+84}" r="190" fill="url(#lg)"/>'
        f'<circle cx="{x}" cy="{y+80}" r="26" fill="#FFF3C4"/><path d="M{x-90} {y+84}a90 84 0 0 1 180 0Z" fill="url(#lp)"/>')
    shelf = ('<rect x="90" y="560" width="690" height="26" rx="8" fill="#B5652B"/><rect x="90" y="560" width="690" height="7" rx="3" fill="#E7A468"/>'
        '<path d="M150 480h150a75 80 0 0 1-150 0Z" fill="#F96A1A"/><ellipse cx="225" cy="480" rx="75" ry="14" fill="#FFB27D"/><circle cx="200" cy="470" r="24" fill="#E23B2E"/><circle cx="245" cy="466" r="27" fill="#5DAA3A"/>'
        '<rect x="360" y="430" width="84" height="130" rx="16" fill="#fff" opacity=".9"/><rect x="360" y="478" width="84" height="82" rx="14" fill="#F9B233"/><rect x="354" y="414" width="96" height="26" rx="8" fill="#7A3A12"/>'
        '<rect x="470" y="460" width="76" height="100" rx="16" fill="#fff" opacity=".9"/><rect x="470" y="498" width="76" height="62" rx="14" fill="#8CC152"/><rect x="464" y="444" width="88" height="26" rx="8" fill="#7A3A12"/>'
        '<path d="M610 490h110l-14 70h-82Z" fill="#E2572B"/><path d="M665 490c-60-10-70-60-60-84 40 6 60 40 60 84c0-50 20-84 64-92c8 40-14 84-64 92Z" fill="#5DAA3A"/>')
    back = (f'<defs>{grad("w","#FFF0DA","#FFD3A1")}{grad("lp","#FF8A3A","#E85410")}{glow("lg","#FFE9A8",.9)}{glow("g","#fff",.95)}</defs><rect width="1920" height="1080" fill="url(#w)"/>{tiles}'
        f'<circle cx="1210" cy="560" r="560" fill="url(#g)"/>{lamp(440,130)}{lamp(820,70)}{lamp(1640,130)}{shelf}'
        + star(890,420,1.2,'#F9B233')+star(1560,520,1.2,'#5DAA3A')+star(1700,680,1.1,'#F96A1A'))
    return back, desk('#E5A56A','#B8713A','#F57A22','#C94A0A','#7E2C04'), dict(src='otaroo/assets/branding/newMascot/03_balanced_meal.png', x=945, w=530, bottom=886, behind=False)

def owolot():
    r = random.Random(4)
    dots = ''.join(f'<circle cx="{r.randint(0,1920)}" cy="{r.randint(0,800)}" r="{r.choice([1.5,2,2.5,3.5])}" fill="#fff" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(130))
    def stack(x, n, base):
        return ''.join(f'<rect x="{x}" y="{base-26*(i+1)}" width="112" height="25" rx="9" fill="{"#F7B733" if i%2 else "#FFCB52"}"/><rect x="{x+10}" y="{base-26*(i+1)+15}" width="92" height="4" rx="2" fill="#B97A10" opacity=".55"/>' for i in range(n))
    hill = '<path d="M0 760Q260 600 560 720T1120 690T1600 700T1920 640V1080H0Z" fill="#3B1A78" opacity=".75"/><path d="M0 830Q400 700 800 800T1920 760V1080H0Z" fill="#2C125E"/>'
    back = (f'<defs>{grad("w","#170A38","#6A35C9")}{glow("g","#C9A2FF",.7)}{grad("m","#FFF6D8","#FFDF94")}</defs><rect width="1920" height="1080" fill="url(#w)"/>{dots}'
        f'<circle cx="1215" cy="520" r="600" fill="url(#g)"/><circle cx="1215" cy="500" r="320" fill="url(#m)"/><circle cx="1010" cy="430" r="34" fill="#F3CC7A" opacity=".6"/><circle cx="1440" cy="620" r="26" fill="#F3CC7A" opacity=".6"/><circle cx="1330" cy="250" r="22" fill="#F3CC7A" opacity=".6"/>'
        f'{hill}' + star(640,330,1.6,'#FFD15C')+star(330,250,1.2,'#D9BEFF')+star(800,520,1,'#FFD15C')+star(1650,320,1.5,'#FFD15C')+star(1770,560,1,'#D9BEFF')+star(160,500,1.1,'#FFD15C'))
    front = desk('#A974F5','#7440CE','#4C2199','#2A0F5E','#1A083F') + stack(500,3,852)+stack(630,6,852)+stack(760,4,852)+stack(1580,5,852)+stack(1710,2,852)
    return back, front, dict(src='owolot/assets/mascot/happy.png', x=890, w=585, bottom=884, behind=True)

def roostart():
    import math
    cx, cy = 1210, 640
    rays = ''.join('<path d="M{} {}L{:.0f} {:.0f}L{:.0f} {:.0f}Z" fill="#fff" opacity=".2"/>'.format(cx, cy, cx+1900*math.cos(a), cy+1900*math.sin(a), cx+1900*math.cos(a+.11), cy+1900*math.sin(a+.11)) for a in [i*math.pi/14 for i in range(28)])
    cloud = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity=".85"><rect x="0" y="40" width="240" height="60" rx="30"/><circle cx="85" cy="45" r="45"/><circle cx="150" cy="35" r="58"/></g>'
    flower = lambda x, y, c: ''.join(f'<circle cx="{x+13*math.cos(k*1.257):.0f}" cy="{y+13*math.sin(k*1.257):.0f}" r="9" fill="{c}"/>' for k in range(5)) + f'<circle cx="{x}" cy="{y}" r="8" fill="#FDB717"/>'
    back = (f'<defs>{grad("w","#FFC46B","#FFF1CF")}{glow("g","#FFF9E0")}{grad("h1","#B9CF72","#8DB255")}{grad("h2","#8FBF5A","#4F8F3F")}</defs><rect width="1920" height="1080" fill="url(#w)"/>{rays}'
        f'<circle cx="{cx}" cy="{cy}" r="560" fill="url(#g)"/><circle cx="{cx}" cy="{cy-60}" r="350" fill="#FFD75E"/><circle cx="{cx}" cy="{cy-60}" r="300" fill="#FFE68F"/>'
        + cloud(450,250,1.1)+cloud(130,400,.85)+cloud(1610,290,1)
        + '<path d="M0 720Q300 560 640 700T1300 720T1920 640V1080H0Z" fill="#F2B262" opacity=".8"/><path d="M0 800Q380 660 800 780T1920 740V1080H0Z" fill="url(#h1)"/>'
        '<path d="M0 900Q600 800 1210 835T1920 900V1080H0Z" fill="url(#h2)"/>'
        + shadow(1205,878,150,'#1F4A18',.45)
        + flower(560,880,'#fff')+flower(720,930,'#FF8A5C')+flower(330,940,'#FF8A5C')+flower(1530,905,'#fff')+flower(1690,950,'#FF8A5C')+flower(150,920,'#fff')+flower(900,900,'#fff'))
    return back, '', dict(src='roostart/assets/branding/logo.png', x=945, w=520, bottom=884, behind=False, unshadow=True)

def llaneslab():
    svg = (dev / 'llaneslab/assets/logo/llaneslab-logo-dark.svg').read_text()
    logo_defs = svg.split('<defs>')[1].split('</defs>')[0]
    polys = ''.join('<polygon' + q.split('>')[0] + '>' for q in svg.split('<polygon')[1:])
    r = random.Random(7)
    dots = ''.join(f'<circle cx="{r.randint(0,1920)}" cy="{r.randint(0,830)}" r="{r.choice([1.5,2,2.5,3.2])}" fill="#fff" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(120))
    neb = lambda i, x, y, rx, ry: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{i})"/>'
    card = lambda x, y, w, h, body: f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="26" fill="#101A30" stroke="#33518A" stroke-width="3"/>{body}</g>'
    # message with a tick, booking calendar, sales bars: the three things LlanesLab builds
    msg = '<circle cx="54" cy="60" r="26" fill="#3B82F6"/><rect x="98" y="38" width="170" height="16" rx="8" fill="#DCE8FF"/><rect x="98" y="68" width="110" height="16" rx="8" fill="#5F78A8"/><circle cx="296" cy="112" r="34" fill="#10B981"/><path d="M280 112l12 12 22-24" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    cal = '<path d="M3 56V26a23 23 0 0 1 23-23H214a23 23 0 0 1 23 23V56Z" fill="#7C3AED"/>' + ''.join(f'<rect x="{26+i*50}" y="{76+j*44}" width="38" height="32" rx="8" fill="{"#38BDF8" if (i,j) in ((1,0),(2,0),(3,2)) else "#26365C"}"/>' for i in range(4) for j in range(3))
    bars = ''.join(f'<rect x="{30+i*44}" y="{170-b}" width="28" height="{b}" rx="8" fill="{c}"/>' for i, (b, c) in enumerate([(50,'#2563EB'),(84,'#3B82F6'),(66,'#3B82F6'),(112,'#38BDF8'),(138,'#22D3EE')]))
    planet = ('<g transform="translate(1690 440) rotate(-16)"><path d="M-185 0a185 44 0 0 1 370 0" fill="none" stroke="#8FB4FF" stroke-width="13" opacity=".55"/><circle r="104" fill="url(#pl)"/>'
        '<path d="M-185 0a185 44 0 0 0 370 0" fill="none" stroke="#C9A2FF" stroke-width="13" opacity=".9"/></g>')
    lap = ('<circle cx="1200" cy="590" r="520" fill="url(#lg)"/><rect x="925" y="420" width="550" height="400" rx="30" fill="#2A3A5E"/><rect x="925" y="420" width="550" height="400" rx="30" fill="none" stroke="#6F8FCB" stroke-width="3"/>'
        f'<rect x="945" y="440" width="510" height="356" rx="14" fill="url(#sc)"/><g transform="translate(1004 426) scale(.383)" filter="url(#ll-glow)">{polys}</g>')
    base = ('<path d="M860 820H1540L1520 852a22 22 0 0 1-18 10H898a22 22 0 0 1-18-10Z" fill="url(#lb)"/><path d="M1120 820h160a12 12 0 0 1-12 13H1132a12 12 0 0 1-12-13Z" fill="#60759F"/>')
    back = (f'<defs>{logo_defs}{glow("n1","#2563EB",.6)}{glow("n2","#7C3AED",.6)}{glow("n3","#DB2777",.45)}{glow("n4","#14B8A6",.4)}{glow("lg","#38BDF8",.42)}{grad("sc","#0B1734","#060A1C")}{grad("lb","#B9C9E8","#7388B3")}'
        '<radialGradient id="pl" cx="35%" cy="30%" r="80%"><stop stop-color="#D08BFF"/><stop offset=".5" stop-color="#7C3AED"/><stop offset="1" stop-color="#2A0F5E"/></radialGradient></defs>'
        '<rect width="1920" height="1080" fill="#060A1C"/>' + neb('n1',250,120,900,620)+neb('n2',1700,420,820,640)+neb('n3',1900,860,560,420)+neb('n4',80,860,680,420)
        + dots + planet + card(470,250,350,168,msg) + card(150,400,240,220,cal) + card(560,540,264,200,bars)
        + star(900,330,1.4,'#38BDF8')+star(420,760,1.1,'#C9A2FF')+star(1560,700,1.1,'#38BDF8')+star(330,290,1.2,'#FFFFFF')+star(1330,290,1.2,'#C9A2FF') + f'<g transform="translate(-55 0)">{lap}</g>')
    return back, desk('#3F7BEA','#1D4FBF','#14295A','#0A1533','#050B1E') + '<g transform="translate(-55 0)">' + shadow(1200,868,330,'#020617',.7) + base + '</g>', None

def peryabox():
    import math
    r = random.Random(11)
    dots = ''.join(f'<circle cx="{r.randint(0,1920)}" cy="{r.randint(0,760)}" r="{r.choice([1.5,2,2.5,3])}" fill="#fff" opacity="{r.uniform(.3,.85):.2f}"/>' for _ in range(110))
    cols = ['#FFD21F','#FF2D3F','#22C3FF','#FF7A1A','#FF4FA0','#3DDC84']
    # Ferris wheel
    cx, cy, R = 560, 500, 250
    wheel = f'<path d="M{cx} {cy}L{cx-150} 880M{cx} {cy}L{cx+150} 880" stroke="#6B4BC4" stroke-width="18" stroke-linecap="round"/>'
    wheel += ''.join(f'<circle cx="{cx}" cy="{cy}" r="{q}" fill="none" stroke="{c}" stroke-width="{k}"/>' for q, c, k in ((R,'#8E6BEA',12),(R-34,'#6B4BC4',6),(90,'#6B4BC4',6)))
    for i in range(12):
        a = i * math.pi / 6
        x, y = cx + R*math.cos(a), cy + R*math.sin(a)
        wheel += f'<path d="M{cx} {cy}L{x:.0f} {y:.0f}" stroke="#8E6BEA" stroke-width="5"/>'
    for i in range(36):
        a = i * math.pi / 18
        wheel += f'<circle cx="{cx+(R-17)*math.cos(a):.0f}" cy="{cy+(R-17)*math.sin(a):.0f}" r="6" fill="{"#FFF3B0" if i%2 else "#FFD21F"}"/>'
    for i in range(12):
        a = i * math.pi / 6
        x, y = cx + R*math.cos(a), cy + R*math.sin(a)
        wheel += f'<g transform="translate({x:.0f} {y:.0f})"><path d="M-30 14H30L22 46a10 10 0 0 1-9 6H-13a10 10 0 0 1-9-6Z" fill="{cols[i%6]}"/><path d="M-34 14a34 30 0 0 1 68 0Z" fill="#FFF6DC"/><circle r="7" fill="#2A1458"/></g>'
    wheel += f'<circle cx="{cx}" cy="{cy}" r="34" fill="#FFD21F"/><circle cx="{cx}" cy="{cy}" r="17" fill="#FF2D3F"/>'
    # sagging strings: bunting on top, bulbs under it
    def sag(x0, x1, y, d, n): return [(x0+(x1-x0)*t/n, y+d*4*(t/n)*(1-t/n)) for t in range(n+1)]
    strings = ''
    for k, (x0, x1) in enumerate(((-40,620),(620,1280),(1280,1960))):
        pts = sag(x0, x1, 60, 95, 12)
        strings += f'<path d="M{x0} 60Q{(x0+x1)/2} 250 {x1} 60" fill="none" stroke="#B79BFF" stroke-width="4"/>'
        strings += ''.join(f'<path d="M{x-21:.0f} {y:.0f}h42l-21 52Z" fill="{cols[(i+k*2)%6]}"/>' for i, (x, y) in enumerate(pts) if 0 < i < 12)
    tent = lambda x, y, k, c: f'<g transform="translate({x} {y}) scale({k})"><path d="M-130 0L0-130 130 0Z" fill="{c}"/><path d="M-44 0L0-130 44 0Z" fill="#FFF6DC"/><rect x="-112" width="224" height="120" fill="{c}"/><rect x="-38" width="76" height="120" fill="#FFF6DC"/><path d="M0-130v-34l34 12-34 12" fill="#FFD21F"/></g>'
    far = tent(140,770,1,'#8A2FB8')+tent(330,790,.8,'#3B5BDB')+tent(860,800,.75,'#8A2FB8')+tent(1640,770,1.05,'#3B5BDB')+tent(1830,795,.85,'#8A2FB8')
    ground = '<path d="M0 850Q960 800 1920 850V1080H0Z" fill="url(#gr)"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="9" fill="#fff" opacity=".07"/>' for x, y, w in ((300,930,130),(760,985,170),(1500,960,150),(1780,1020,120),(120,1030,110)))
    # The jeepney icon has a solid dark backing: clear near-black areas joined to the edge, then restore tyres.
    icon = Image.open(dev / 'peryabox/public/games/kaskashero-icon.png').convert('RGB')
    mask = icon.convert('RGB').point(lambda v: 255 if v > 50 else 0).convert('L').point(lambda v: 255 if v else 0)
    ImageDraw.floodfill(mask, (0, 0), 128)
    mask = mask.point(lambda v: 0 if v == 128 else 255)
    jeep = icon.convert('RGBA'); jeep.putalpha(mask.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.8)))
    jeep = jeep.crop(mask.getbbox()); jeep.save(here / 'jeep.png')
    jh = round(300 * jeep.height / jeep.width)
    back = (f'<defs>{grad("w","#140A32","#7A2C9E")}{grad("gr","#4A2384","#1B0C3C")}{glow("g","#FFB84D",.75)}{glow("g2","#FF4FA0",.4)}</defs><rect width="1920" height="1080" fill="url(#w)"/>{dots}'
        f'<circle cx="560" cy="560" r="520" fill="url(#g2)"/><g opacity=".75">{far}</g>{wheel}<circle cx="1200" cy="560" r="560" fill="url(#g)"/>{ground}{strings}'
        + shadow(1195,892,290,'#0B0420',.75) + shadow(700,930,150,'#0B0420',.7)
        + star(1560,330,1.5,'#FFD21F')+star(900,330,1.3,'#FFD21F')+star(1860,470,1.1,'#22C3FF')+star(200,330,1.2,'#FF7AB8'))
    tyres = ''.join(f'<rect x="{x}" y="880" width="52" height="54" rx="14" fill="#120824"/>' for x in (578, 770))
    def booth(x, y, c, c2, sign):
        stripes = ''.join(f'<path d="M{-160+i*64} -250h64v56a32 30 0 0 1-64 0Z" fill="{c if i%2==0 else "#FFF6DC"}"/>' for i in range(5))
        bulbs = ''.join(f'<circle cx="{-140+i*40}" cy="-262" r="8" fill="{"#FFF3B0" if i%2 else "#FFD21F"}"/>' for i in range(8))
        return (shadow(x, y, 190, '#0B0420', .7) + f'<g transform="translate({x} {y})"><rect x="-140" y="-230" width="280" height="150" fill="#22104A"/>'
            f'<rect x="-146" y="-230" width="18" height="226" fill="#FFD21F"/><rect x="128" y="-230" width="18" height="226" fill="#FFD21F"/>'
            f'<rect x="-156" y="-92" width="312" height="92" rx="8" fill="{c}"/><rect x="-166" y="-104" width="332" height="22" rx="8" fill="#FFD21F"/>'
            + ''.join(f'<rect x="{-120+i*96}" y="-82" width="48" height="82" fill="{c2}"/>' for i in range(3)) +
            f'{stripes}<rect x="-172" y="-276" width="344" height="28" rx="12" fill="#2A1458"/>{bulbs}{sign}</g>')
    kap = (dev / 'peryabox/public/games/kapitanod-icon.svg').as_uri()
    right = booth(1700, 900, '#2F7DE1', '#1C5BB0', f'<circle cy="-345" r="92" fill="#FFD21F"/><image href="{kap}" x="-78" y="-423" width="156" height="156" style="clip-path:circle(50%)"/>')
    left = booth(210, 900, '#FF4FA0', '#C92C78', '<circle cy="-345" r="92" fill="#FFD21F"/><circle cy="-345" r="78" fill="#7A2C9E"/><text y="-303" text-anchor="middle" font-family="Avenir Next" font-weight="900" font-size="118" fill="#FFF6DC">?</text>')
    front = left + right + tyres + f'<image href="{(here/"jeep.png").as_uri()}" x="550" y="{912-jh}" width="300" height="{jh}"/>'
    return back, front, dict(src='peryabox/assets/logov2.png', x=895, w=590, bottom=900, behind=True)

for fn in (kalamooo, folingoo, otaroo, owolot, roostart, llaneslab, peryabox):
    back, front, m = fn()
    img = sh = ''
    if m:
        im = Image.open(dev / m['src']).convert('RGBA')
        if m.get('unshadow'):  # drop the baked pale floor ellipse under the feet
            px = im.load()
            for y in range(int(im.height * .868), im.height):
                for x in range(im.width):
                    r, g, b, a = px[x, y]
                    if min(r, g, b) > (95 if fn is kalamooo else 150) and max(r, g, b) - min(r, g, b) < (28 if fn is kalamooo else 60): px[x, y] = (0, 0, 0, 0)
        im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
        h = round(m['w'] * im.height / im.width)
        im.resize((m['w'], h), Image.LANCZOS).save(here / 'mascot.png')
        img = f'<image href="{(here/"mascot.png").as_uri()}" x="{m["x"]}" y="{m["bottom"]-h}" width="{m["w"]}" height="{h}"/>'
        sh = '' if m['behind'] or not front else shadow(m['x']+m['w']*.54, m['bottom']-8, 160, '#3C1E08', .5)
    page = here / 'page.html'
    page.write_text('<!doctype html><meta charset="utf-8"><style>*{margin:0}svg{display:block}body{overflow:hidden}</style>'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><defs>{BLUR}</defs>{back}' + (img + front if m and m['behind'] else front + sh + img) + '</svg>')
    subprocess.run([CH, '--headless', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1920,1080',
        f'--screenshot={here.parent/fn.__name__}.png', page.as_uri()], check=True, capture_output=True)
for f in ('page.html', 'mascot.png', 'jeep.png'): (here / f).unlink()
