# Template for WENA 1080x1080 carousel slides (cover, key dates/numbers, checklist, CTA).
# Copy and edit the text per article. Fonts: download Poppins (Bold/ExtraBold/SemiBold) and Inter from github.com/google/fonts into ./fonts/. Logo: assets/logo-360.png.
# Example output: 2026-12-20 year-end checklist post.
from PIL import Image, ImageDraw, ImageFont
F='fonts/'; DEEP=(11,45,74); BLUE=(0,98,160); SAFF=(243,144,25); CREAM=(251,248,243); WHITE=(255,255,255)
def font(n,s): return ImageFont.truetype(F+n,s)
inter=lambda s,w=500: (lambda f:(f.set_variation_by_axes([14,w]) or f))(ImageFont.truetype(F+'Inter.ttf',s))
logo=Image.open('/home/claude/wena/assets/logo-360.png').convert('RGBA')
def wrap(d,text,fnt,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=fnt)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def base(bg):
    im=Image.new('RGB',(1080,1080),bg); return im, ImageDraw.Draw(im)
def footer(im,d,dark=True):
    # logo chip bottom-left on white rounded box
    chip=Image.new('RGBA',(200,145),(255,255,255,255)); 
    l=logo.copy(); l.thumbnail((170,123)); chip.paste(l,((200-l.width)//2,(145-l.height)//2),l)
    mask=Image.new('L',chip.size,0); ImageDraw.Draw(mask).rounded_rectangle((0,0,199,144),22,fill=255)
    im.paste(chip,(70,875),mask)
    d.text((1010,950),'wena.co.in',font=font('Poppins-SemiBold.ttf',36),fill=WHITE if dark else DEEP,anchor='rm')
def slide_cover(path):
    im,d=base(DEEP)
    d.rounded_rectangle((70,80,420,140),30,fill=SAFF); d.text((245,110),'Year-end checklist',font=font('Poppins-SemiBold.ttf',30),fill=DEEP,anchor='mm')
    y=200
    for ln in wrap(d,'10 things to do before 31 December',font('Poppins-ExtraBold.ttf',96),940):
        d.text((70,y),ln,font=font('Poppins-ExtraBold.ttf',96),fill=WHITE); y+=112
    y+=20
    for ln in wrap(d,'Two tax deadlines, insurance renewals, nominees and 3 goals for 2027. One weekend is enough.',inter(38,500),900):
        d.text((70,y),ln,font=inter(38,500),fill=(214,226,238)); y+=54
    footer(im,d); im.save(path,quality=92)
def slide_dates(path):
    im,d=base(CREAM)
    d.text((70,90),'The dates that matter',font=font('Poppins-ExtraBold.ttf',64),fill=DEEP)
    rows=[('31 Dec 2026','Last day to file a belated return for FY 2025-26',True),('31 Dec 2026','Revise a filed return without the late fee',True),('31 Mar 2027','Final date to revise (fee applies after 31 Dec)',False),('Jan–Feb','HR collects investment proofs (old regime)',False)]
    y=210
    for a,b,hot in rows:
        col=SAFF if hot else BLUE
        d.rounded_rectangle((70,y,1010,y+150),24,fill=WHITE,outline=col,width=5)
        d.text((105,y+30),a,font=font('Poppins-Bold.ttf',44),fill=(199,106,0) if hot else BLUE)
        d.text((105,y+92),b,font=inter(30,500),fill=(42,42,44))
        y+=170
    im2=im; d2=ImageDraw.Draw(im2); 
    d2.rectangle((0,900,1080,1080),fill=DEEP); footer(im2,d2); im2.save(path,quality=92)
def slide_list(path):
    im,d=base(WHITE)
    d.text((70,80),'Your 10-point checklist',font=font('Poppins-ExtraBold.ttf',60),fill=DEEP)
    items=['File a missed return','Check your AIS','Gather tax proofs','Use a carried-forward LTA','Note insurance renewals','Update nominees','Plan card repayments','Top up your safety net','Find forgotten accounts','Write 3 goals for 2027']
    for i,t in enumerate(items):
        col=i//5; row=i%5; x=70+col*480; y=200+row*130
        d.ellipse((x,y,x+64,y+64),fill=BLUE); d.text((x+32,y+32),str(i+1),font=font('Poppins-Bold.ttf',30),fill=WHITE,anchor='mm')
        for k,ln in enumerate(wrap(d,t,inter(31,600),370)): d.text((x+82,y+4+k*38),ln,font=inter(31,600),fill=DEEP)
    d.rectangle((0,900,1080,1080),fill=DEEP); footer(im,d); im.save(path,quality=92)
def slide_cta(path):
    im,d=base(BLUE)
    y=170
    for ln in wrap(d,'Tick off the full checklist this weekend',font('Poppins-ExtraBold.ttf',84),940):
        d.text((70,y),ln,font=font('Poppins-ExtraBold.ttf',84),fill=WHITE); y+=100
    y+=30
    for ln in wrap(d,'Interactive checklist, key dates and a quick quiz on the WENA blog.',inter(40,500),900):
        d.text((70,y),ln,font=inter(40,500),fill=(230,241,248)); y+=56
    d.rounded_rectangle((70,y+40,560,y+130),45,fill=SAFF); d.text((315,y+85),'Link in bio',font=font('Poppins-Bold.ttf',40),fill=DEEP,anchor='mm')
    footer(im,d); im.save(path,quality=92)
slide_cover('1-cover.jpg'); slide_dates('2-dates.jpg'); slide_list('3-checklist.jpg'); slide_cta('4-cta.jpg')
