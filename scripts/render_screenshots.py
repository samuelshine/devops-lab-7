import sys, os, re, textwrap
from PIL import Image, ImageDraw, ImageFont
S = sys.argv[1]; OUT = sys.argv[2]
order = open(os.path.join(S, "order.txt")).read().split()
reg = ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', 26, index=0)
bold = ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', 26, index=1)
title_f = ImageFont.truetype('/System/Library/Fonts/SFNS.ttf', 24)
CW = reg.getlength('M'); LH = 36; PAD = 28; BAR = 56; MAXC = 124
BG = (30, 31, 36); FG = (220, 223, 228); GREEN = (126, 211, 135); BLUE = (122, 176, 255); RED = (255, 123, 114); DIM=(150,155,165)
URLS = {'gha-runs':'github.com/samuelshine/devops-lab-7/actions','gha-fail':'github.com/samuelshine/devops-lab-7/actions/runs/46578042596',
 'gha-graph':'github.com/samuelshine/devops-lab-7/actions/runs/46578205383','gha-app':'localhost:8082',
 'jenkins-home':'localhost:8080','jenkins-stages':'localhost:8080/job/pipeline-demo','jenkins-console':'localhost:8080/job/pipeline-demo/2/console',
 'jenkins-app':'localhost:8081','jenkins-auto':'localhost:8080/job/pipeline-demo'}
PROMPT = 'samuel@macbook lab-7 % '
def frame(w, h, title, bg=BG, dark=True):
    img = Image.new('RGB', (w, h), (0,0,0,0) if False else (236,236,236))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0,0,w-1,h-1], 18, fill=bg)
    d.rounded_rectangle([0,0,w-1,BAR+18], 18, fill=(52,54,60) if dark else (232,232,232))
    d.rectangle([0,BAR,w-1,BAR+18], fill=bg)
    for i,c in enumerate([(255,95,87),(254,188,46),(40,200,64)]):
        d.ellipse([24+i*34, BAR//2-10, 44+i*34, BAR//2+10], fill=c)
    tw = d.textlength(title, font=title_f)
    d.text(((w-tw)/2, BAR//2-14), title, font=title_f, fill=(200,200,205) if dark else (70,70,70))
    return img, d
def terminal(name, out):
    raw = open(os.path.join(S,'tx',name+'.txt')).read().rstrip('\n').split('\n')
    lines = []
    for l in raw:
        l = l.rstrip().replace('\t','    ').replace('ℹ','i')
        if len(l) <= MAXC: lines.append(l)
        else:
            first = True
            while l:
                lines.append(('' if first else '  ') + l[:MAXC if first else MAXC-2]); l = l[MAXC if first else MAXC-2:]; first=False
    cols = max(60, max(len(l) for l in lines))
    w = int(PAD*2 + cols*CW); h = BAR + PAD*2 + LH*len(lines)
    img, d = frame(w, h, 'samuel — lab-7 — zsh')
    y = BAR + PAD
    for l in lines:
        x = PAD
        if l.startswith(PROMPT):
            d.text((x,y), 'samuel@macbook', font=bold, fill=GREEN); x += CW*14
            d.text((x,y), ' lab-7 %', font=bold, fill=BLUE); x += CW*8
            d.text((x,y), l[len(PROMPT)-1:], font=bold, fill=FG)
        else:
            col = FG
            if l.startswith('PASS') or l.endswith(' 0 failed') or l.startswith('✔') or 'Finished: SUCCESS' in l or 'success' in l[:30]: col = GREEN
            elif re.search(r'\b(Error|ERROR|FAIL |Failed|failed|FAILURE|failure|not found|Cannot find|ErrImagePull|BackoffLimitExceeded|rejected)\b', l): col = RED
            elif 'Succeeded' in l and 'Phase' in l: col = GREEN
            d.text((x,y), l, font=reg, fill=col)
        y += LH
    img.save(out)
def browser(name, out):
    key = name.split('-',1)[1]; url = URLS[key]
    shot = Image.open(os.path.join(S,'shots',key+'.png')).convert('RGB')
    w, h = shot.size; top = BAR + 44
    img, d = frame(w, h+top, '', bg=(255,255,255), dark=False)
    d.rectangle([0,BAR,w,top], fill=(242,242,242))
    d.rounded_rectangle([140, BAR+4, w-140, top-8], 10, fill=(255,255,255), outline=(210,210,210))
    d.text((160, BAR+8), ('https://' if url.startswith('github') else 'http://')+url, font=title_f, fill=(60,60,60))
    img.paste(shot, (0, top))
    img.save(out)
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT,f))
for i, n in enumerate(order, 1):
    isb = n.startswith('@'); n = n.lstrip('@')
    out = os.path.join(OUT, f"{i:02d}-{n.split('-',1)[1]}.png")
    (browser if isb else terminal)(n, out)
    print(out)
