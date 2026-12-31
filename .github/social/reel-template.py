# Template for WENA daily vertical reels (YouTube Shorts), 1080x1920 at 30 fps, with an original plain background track.
# Copy to a working copy next to this file (or fix the logo path) and edit the text in cover/nums/rules/quarters/cta per article.
#   python3 reel-template.py check   -> check.png, one frame per scene: look at it before rendering
#   python3 reel-template.py render  -> reel.mp4
# Needs Pillow, numpy, ffmpeg and Poppins Bold/Medium (set POPPINS_DIR if the fonts are elsewhere).
# Example output: 30 Dec 2026 New Year resolutions Short, https://youtube.com/shorts/U8o-zpDvvYA
import os,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
G=os.environ.get('POPPINS_DIR','/usr/share/fonts/truetype/google-fonts')+'/Poppins-'
B=lambda s:ImageFont.truetype(G+'Bold.ttf',s); M=lambda s:ImageFont.truetype(G+'Medium.ttf',s)
W,H,FPS=1080,1920,30
DEEP=(11,45,74);BLUE=(0,98,160);SAFF=(243,144,25);CREAM=(251,248,243);WHITE=(255,255,255);OR=(199,106,0);INK=(42,42,44);PALE=(214,226,238)
L0=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/logo-360.png')).convert('RGBA')
_d=ImageDraw.Draw(Image.new('RGB',(9,9)))
def wrap(t,f,m):
    L=[];c=''
    for w in t.split():
        n=(c+' '+w).strip()
        if _d.textlength(n,font=f)<=m:c=n
        else:L.append(c);c=w
    return L+[c]
def text(t,f,fill,lh,m=900):
    ls=wrap(t,f,m);im=Image.new('RGBA',(m+10,lh*len(ls)+30),fill+(0,));d=ImageDraw.Draw(im)
    for i,l in enumerate(ls):d.text((0,i*lh),l,font=f,fill=fill)
    return im
def box(w,h,r,fill,out=None,ow=5):
    s=Image.new('RGBA',(w*2,h*2),(fill if fill else out)+(0,));ImageDraw.Draw(s).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=fill,outline=out,width=ow*2)
    return s.resize((w,h),Image.LANCZOS)
def pill(t,w,h,fs):
    p=box(w,h,h//2,SAFF);ImageDraw.Draw(p).text((w//2,h//2),t,font=B(fs),fill=DEEP,anchor='mm');return p
def logo(w=250,h=180):
    c=box(w,h,26,WHITE);l=L0.copy();l.thumbnail((w-36,h-26));c.alpha_composite(l,((w-l.width)//2,(h-l.height)//2));return c
X=80
def cover():
    e=[(pill('New Year 2027',380,72,36),X,400,.1)];y=520
    for i,l in enumerate(['Financial','resolutions','that actually','stick']): e.append((text(l,B(122),WHITE,140),X,y,.25+i*.18));y+=142
    e.append((text('Small, automatic, measurable. And just one goal per quarter.',M(48),PALE,68,840),X,y+40,1.2));e.append((logo(),X,1330,.1));return DEEP,e,4.2
def nums():
    e=[(text('Small habits, yearly totals',B(82),DEEP,98),X,330,.1)]
    for i,(a,b) in enumerate([('₹36,500 a year','Save ₹100 a day'),('₹26,000 a year','Save ₹500 a week'),('₹24,000 a year','Save ₹2,000 a month'),('₹60,000 a year','Save ₹5,000 a month')]):
        c=SAFF if i%2==0 else BLUE;b0=box(880,190,28,WHITE,c,6);d=ImageDraw.Draw(b0)
        d.text((44,62),b,font=M(42),fill=INK,anchor='lm');d.text((44,128),a,font=B(62),fill=OR if i%2==0 else BLUE,anchor='lm');e.append((b0,X,570+i*212,.6+i*.6))
    e.append((text('Savings only, before any returns',M(36),(90,90,95),50),X,1430,3.0));return CREAM,e,6.6
def rules():
    e=[(text('Make 2027 resolutions stick',B(82),DEEP,98),X,330,.1)]
    for i,t in enumerate(['Start small','Automate it on payday','Give it a number and a date','One goal at a time']):
        r=Image.new('RGBA',(900,120),DEEP+(0,));c=box(104,104,52,BLUE);r.alpha_composite(c,(0,8));d=ImageDraw.Draw(r)
        d.text((52,60),str(i+1),font=B(50),fill=WHITE,anchor='mm');d.text((136,60),t,font=B(48),fill=DEEP,anchor='lm');e.append((r,X,620+i*180,.6+i*.65))
    return WHITE,e,6.0
def quarters():
    e=[(text('One goal per quarter',B(82),WHITE,98),X,330,.1)]
    for i,(q,m,t) in enumerate([('Q1','Jan–Mar','Emergency fund'),('Q2','Apr–Jun','Insurance and nominees'),('Q3','Jul–Sep','Clear costly debt'),('Q4','Oct–Dec','Raise long-term savings')]):
        b0=box(880,190,28,(20,62,98));d=ImageDraw.Draw(b0);d.text((44,60),f'{q}  {m}',font=B(40),fill=SAFF,anchor='lm');d.text((44,126),t,font=B(52),fill=WHITE,anchor='lm');e.append((b0,X,570+i*212,.6+i*.6))
    return DEEP,e,6.4
def cta():
    e=[(text('Set up one auto-transfer this week',B(104),WHITE,124,900),X,420,.1),(text('Checklist, yearly totals and a quick quiz on the WENA blog.',M(48),(230,241,248),68,840),X,960,.7),(pill('wena.co.in/blog',560,110,50),X,1140,1.1),(logo(),X,1330,.1)]
    return BLUE,e,4.8
S=[f() for f in (cover,nums,rules,quarters,cta)]
def frame(s,t):
    bg,e,D=s;im=Image.new('RGB',(W,H),bg)
    for a,x,y,t0 in e:
        p=min(max((t-t0)/.5,0),1)
        if p<=0:continue
        k=1-(1-p)**3
        if k<1:a=a.copy();a.putalpha(a.getchannel('A').point(lambda v:int(v*k)))
        im.paste(a,(x,round(y+46*(1-k))),a)
    return im
T=sum(s[2] for s in S)
if sys.argv[1]=='check':
    o=Image.new('RGB',(5*440,768),'gray')
    for i,s in enumerate(S):o.paste(frame(s,s[2]-.1).resize((432,768)),(i*440,0))
    o.save('check.png');print(T);sys.exit()
p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p v.tmp.mp4'.split(),stdin=subprocess.PIPE)
prev=None
for s in S:
    for f in range(round(s[2]*FPS)):
        im=frame(s,f/FPS)
        if prev is not None and f<9:im=Image.blend(prev,im,(f+1)/10)
        p.stdin.write(im.tobytes())
    prev=im
p.stdin.close();assert p.wait()==0

def music(TOTAL):
    import numpy as np,wave
    sr=44100;T=TOTAL;n=int(sr*T);o=np.zeros((n,2));bar=3.5
    f=lambda m:440*2**((m-69)/12)
    def add(m,t0,d,g,kind,pan=.5):
        i=int(t0*sr);k=min(int(d*sr),n-i)
        if k<=0:return
        t=np.arange(k)/sr
        if kind=='pad':
            e=np.minimum(t/.9,1)*np.minimum((d-t)/.9,1).clip(0);w=sum(np.sin(2*np.pi*f(m)*(1+q)*t) for q in(-.0015,.0015))+.15*np.sin(4*np.pi*f(m)*t)
        else:
            e=np.minimum(t/.008,1)*np.exp(-t*2.6);w=np.sin(2*np.pi*f(m)*t)+.25*np.sin(4*np.pi*f(m)*t)*np.exp(-t*4)
        o[i:i+k,0]+=g*w*e*(1-pan);o[i:i+k,1]+=g*w*e*pan
    ch=[(50,57,62,66),(47,54,59,62),(43,55,59,62),(45,57,61,64)]*5
    for b,c in enumerate(ch):
        for m in c:add(m,b*bar,bar+.8,.06 if m>50 else .1,'pad')
        for j,k in enumerate([1,2,3,2,1,3,2,1]):add(c[k]+12,b*bar+j*bar/8,1.6,.11,'pl',.35+.3*(j%2))
    w=o.copy()
    for d,g in((.21,.28),(.37,.2),(.53,.12)):
        s=int(d*sr);w[s:]+=g*o[:-s,::-1]
    w*=.5/np.abs(w).max()
    with wave.open('m.wav','wb') as h:h.setnchannels(2);h.setsampwidth(2);h.setframerate(sr);h.writeframes((w*32767).astype('<i2').tobytes())
music(T)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','v.tmp.mp4','-i','m.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'afade=t=in:d=0.6,afade=t=out:st={T-2.2}:d=2.2,loudnorm=I=-18:TP=-2','-ar','48000','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','reel.mp4'],check=True)
os.remove('v.tmp.mp4');os.remove('m.wav')
