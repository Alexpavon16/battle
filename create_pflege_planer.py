#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib.units import inch, mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import calendar, os
from datetime import date, timedelta

OUTPUT = '/home/user/battle/Pflege_Planer_2026.pdf'
YEAR = 2026
PW = 6 * inch
PH = 9 * inch
M  = 0.42 * inch

# ── FEIERTAGE ───────────────────────────────────────────────
FEIERTAGE = {
    date(2026,1,1):'Neujahr', date(2026,4,3):'Karfreitag',
    date(2026,4,5):'Ostersonntag', date(2026,4,6):'Ostermontag',
    date(2026,5,1):'Tag der Arbeit', date(2026,5,14):'Himmelfahrt',
    date(2026,5,24):'Pfingstsonntag', date(2026,5,25):'Pfingstmontag',
    date(2026,10,3):'Tag d. Einheit',
    date(2026,12,25):'1. Weihnachtstag', date(2026,12,26):'2. Weihnachtstag',
}

# ── FARBEN ──────────────────────────────────────────────────
PK1=HexColor('#C2185B'); PK2=HexColor('#E91E8C'); PK3=HexColor('#F06292')
PK4=HexColor('#F8BBD9'); PK5=HexColor('#FCE4EC'); PK6=HexColor('#FFF0F7')
TL1=HexColor('#00796B'); TL2=HexColor('#009688'); TL3=HexColor('#4DB6AC')
TL4=HexColor('#B2DFDB'); TL5=HexColor('#E0F2F1')
PU1=HexColor('#7B1FA2'); PU2=HexColor('#AB47BC'); PU3=HexColor('#E1BEE7')
PU4=HexColor('#F3E5F5'); PU5=HexColor('#FAF0FF')
YL =HexColor('#FFA000'); YL2=HexColor('#FFF8E1')
RD =HexColor('#C62828')
GR1=HexColor('#212121'); GR2=HexColor('#424242'); GR3=HexColor('#757575')
GR4=HexColor('#BDBDBD'); GR5=HexColor('#E0E0E0'); GR6=HexColor('#F5F5F5')
WH =HexColor('#FFFFFF')

MONTH_COL = [
    (PK2,PK5),(PU2,PU4),(TL2,TL5),(PK1,PK5),(TL1,TL5),(PU1,PU4),
    (PK2,PK5),(TL2,TL5),(PU2,PU4),(PK1,PK5),(TL1,TL5),(PU2,PU4),
]

# ── TEXTE ───────────────────────────────────────────────────
MONATE=['Januar','Februar','März','April','Mai','Juni',
        'Juli','August','September','Oktober','November','Dezember']
TAGE_K=['Mo','Di','Mi','Do','Fr','Sa','So']
TAGE_L=['Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag','Sonntag']

MONAT_ZITATE=[
    'Ein neues Jahr voller Möglichkeiten – du bist bereit!',
    'Deine Fürsorge verändert das Leben deiner Patienten.',
    'Mit jedem Frühling kommt neue Kraft und neues Licht.',
    'Mit Herz und Hingabe – das ist echte Pflege.',
    'Jeder Tag ist eine Chance, etwas Gutes zu tun.',
    'Deine Energie ist ansteckend – verbreite das Positive!',
    'In deinen Händen liegt die Kraft zu heilen.',
    'Die schönste Berufung: für andere da zu sein.',
    'Nimm dir Zeit für dich – du kannst nur geben, was du hast.',
    'Dein Einsatz wird gesehen und von Herzen geschätzt.',
    'Auch in der Stille liegt Stärke. Atme durch.',
    'Ein erfülltes Jahr – danke für alles, was du gegeben hast!',
]
WOCHEN_ZITATE=[
    'Atme tief durch – du schaffst das!','Heute gibst du dein Bestes.',
    'Jeder Schritt zählt.','Du bist stärker, als du denkst.',
    'Deine Wärme macht den Unterschied.','Glaube an dich.',
    'Du bist nicht allein.','Kleine Gesten, große Wirkung.',
    'Heute ist ein guter Tag.','Danke, dass es dich gibt.',
    'Deine Arbeit ist wertvoll.','Lächle – es wirkt Wunder.',
    'Sei stolz auf dich.','Dein Herz ist deine Stärke.',
    'Schritt für Schritt.','Heute machst du einen Unterschied.',
    'Du bist der Sonnenschein vieler Menschen.','Auch schwere Tage enden.',
    'Du bist genug.','Pflege kommt von Herzen.',
    'Dein Lächeln ist Medizin.','Heute zählt.',
    'Sei gut zu dir.','In der Ruhe liegt die Kraft.',
    'Deine Hände heilen, dein Herz tröstet.',
    'Du trägst Licht in die Dunkelheit.',
    'Jede Übergabe ist ein neuer Start.',
    'Dein Mitgefühl ist deine Superkraft.',
    'Morgen ist ein neuer Tag.','Das Beste an dir: du bist du.',
    'Zusammen seid ihr stark.','Du wirst gebraucht und geschätzt.',
    'Stärke zeigt sich in der Fürsorge.',
    'Du gehst den Weg mit Würde und Herz.',
    'Lass los, was dich herunterzieht.',
    'Du hast alles, was du brauchst.',
    'Dankbarkeit beginnt bei dir.',
    'Keine Aufgabe ist zu klein.',
    'Vertraue dir – du weißt, was du tust.',
    'Heute und immer: Du bist toll!',
    'Du machst es möglich.',
    'Dein Wert liegt nicht in deiner Produktivität.',
    'Du bist ein Geschenk für deine Patienten.',
    'Bleib bei dir – du bist auf dem richtigen Weg.',
    'Weitermachen – jeden Tag ein bisschen mehr.',
    'Sei geduldig mit dir selbst.',
    'Du gibst so viel – vergiss nicht dich selbst.',
    'Dein Einsatz verändert das Leben anderer.',
    'Heute eine kleine Pause – du verdienst es.',
    'Du bist unverzichtbar und wunderbar.',
    'Das Beste kommt noch – weiter so!',
    'Mit Liebe pflegen – das bist du.',
]

# ── FONTS ────────────────────────────────────────────────────
R='Helvetica'; B='Helvetica-Bold'; RI='Helvetica-Oblique'

def setup_fonts():
    global R, B, RI
    pairs=[
        ('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
         '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'),
        ('/usr/share/fonts/truetype/freefont/FreeSans.ttf',
         '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'),
    ]
    for rp,bp in pairs:
        if os.path.exists(rp) and os.path.exists(bp):
            try:
                pdfmetrics.registerFont(TTFont('PF_R',rp))
                pdfmetrics.registerFont(TTFont('PF_B',bp))
                R,B,RI='PF_R','PF_B','PF_R'
                print(f'  Fonts: {os.path.basename(rp)}')
                return
            except: pass
    print('  Fonts: Helvetica (umlauts may vary)')

# ── PRIMITIVES ───────────────────────────────────────────────
def fb(c,x,y,w,h,col):
    c.setFillColor(col); c.rect(x,y,w,h,fill=1,stroke=0)

def rr(c,x,y,w,h,rad,fc=None,sc=None,sw=0.5):
    if fc: c.setFillColor(fc)
    if sc: c.setStrokeColor(sc); c.setLineWidth(sw)
    c.roundRect(x,y,w,h,rad,fill=1 if fc else 0,stroke=1 if sc else 0)

def tx(c,text,x,y,sz=9,fnt=None,col=None,align='l'):
    c.setFillColor(col or GR1); c.setFont(fnt or R,sz)
    s=str(text)
    if align=='c': c.drawCentredString(x,y,s)
    elif align=='r': c.drawRightString(x,y,s)
    else: c.drawString(x,y,s)

def ln(c,x1,y1,x2,y2,col=GR5,lw=0.4):
    c.setStrokeColor(col); c.setLineWidth(lw); c.line(x1,y1,x2,y2)

def chk(c,x,y,sz=3.2*mm,col=None):
    c.setStrokeColor(col or TL2); c.setLineWidth(0.7)
    c.roundRect(x,y,sz,sz,1,fill=0,stroke=1)

def draw_lines(c,x,y,w,n,lh=5*mm,col=GR5):
    for i in range(n): ln(c,x,y+i*lh,x+w,y+i*lh,col,0.3)

# ── ICONS ────────────────────────────────────────────────────
def heart(c,cx,cy,s,col):
    c.setFillColor(col)
    p=c.beginPath()
    p.moveTo(cx,cy-s*0.28)
    p.curveTo(cx-s*0.5,cy-s*0.55,cx-s*0.8,cy+s*0.1,cx,cy+s*0.5)
    p.curveTo(cx+s*0.8,cy+s*0.1,cx+s*0.5,cy-s*0.55,cx,cy-s*0.28)
    p.close(); c.drawPath(p,fill=1,stroke=0)

def cross_icon(c,cx,cy,size,col):
    s=size*0.35; c.setFillColor(col)
    c.roundRect(cx-s/2,cy-size/2,s,size,1,fill=1,stroke=0)
    c.roundRect(cx-size/2,cy-s/2,size,s,1,fill=1,stroke=0)

def stethoscope(c,cx,cy,size,col):
    lw=size*0.07
    c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(lw)
    c.circle(cx,cy-size*0.35,size*0.13,fill=1,stroke=0)
    for sx in [1,-1]:
        p=c.beginPath()
        p.moveTo(cx,cy-size*0.22)
        p.curveTo(cx,cy+size*0.15,cx+sx*size*0.37,cy+size*0.15,
                  cx+sx*size*0.37,cy-size*0.05)
        if sx==1:
            p.curveTo(cx+sx*size*0.37,cy-size*0.2,cx+sx*size*0.27,
                      cy-size*0.33,cx+sx*size*0.22,cy-size*0.38)
        c.drawPath(p,fill=0,stroke=1)
    c.circle(cx+size*0.22,cy-size*0.38,lw*0.8,fill=1,stroke=0)
    c.circle(cx-size*0.37,cy-size*0.05,lw*0.8,fill=1,stroke=0)

def syringe(c,cx,cy,size,col,angle=30):
    c.saveState(); c.translate(cx,cy); c.rotate(angle)
    c.setFillColor(col)
    c.roundRect(-size*0.38,-size*0.09,size*0.52,size*0.18,2,fill=1,stroke=0)
    c.setFillColor(GR4)
    c.rect(size*0.14,-size*0.055,size*0.08,size*0.11,fill=1,stroke=0)
    c.setStrokeColor(GR3); c.setLineWidth(size*0.025)
    c.line(size*0.22,0,size*0.5,0)
    c.setFillColor(col)
    c.rect(-size*0.45,-size*0.115,size*0.08,size*0.23,fill=1,stroke=0)
    c.setStrokeColor(WH); c.setLineWidth(0.5)
    for i in range(3): c.line(-size*0.25+i*size*0.12,-size*0.05,-size*0.25+i*size*0.12,size*0.05)
    c.restoreState()

def thermometer(c,cx,cy,size,col):
    c.setFillColor(col)
    c.circle(cx,cy-size*0.35,size*0.13,fill=1,stroke=0)
    c.roundRect(cx-size*0.055,cy-size*0.35,size*0.11,size*0.65,size*0.055,fill=1,stroke=0)
    c.setFillColor(WH)
    c.roundRect(cx-size*0.025,cy-size*0.08,size*0.05,size*0.3,size*0.025,fill=1,stroke=0)

def ecg_line(c,x,y,w,h,col,lw=1.5):
    c.setStrokeColor(col); c.setLineWidth(lw)
    p=c.beginPath()
    p.moveTo(x,y); p.lineTo(x+w*0.18,y)
    p.curveTo(x+w*0.22,y+h*0.3,x+w*0.26,y+h*0.3,x+w*0.3,y)
    p.lineTo(x+w*0.34,y); p.lineTo(x+w*0.37,y-h*0.3)
    p.lineTo(x+w*0.40,y+h*1.0); p.lineTo(x+w*0.43,y-h*0.5)
    p.lineTo(x+w*0.47,y); p.lineTo(x+w*0.52,y)
    p.curveTo(x+w*0.55,y+h*0.6,x+w*0.62,y+h*0.6,x+w*0.65,y)
    p.lineTo(x+w,y); c.drawPath(p,fill=0,stroke=1)

def pill(c,cx,cy,w,h,c1,c2):
    r=h/2
    c.setFillColor(c1); c.circle(cx-w/2+r,cy,r,fill=1,stroke=0)
    c.rect(cx-w/2+r,cy-r,w/2-r,h,fill=1,stroke=0)
    c.setFillColor(c2); c.circle(cx+w/2-r,cy,r,fill=1,stroke=0)
    c.rect(cx,cy-r,w/2-r,h,fill=1,stroke=0)

def clipboard(c,cx,cy,size,col):
    c.setFillColor(col)
    c.roundRect(cx-size*0.38,cy-size*0.48,size*0.76,size*0.96,3,fill=1,stroke=0)
    c.setFillColor(WH)
    c.roundRect(cx-size*0.28,cy-size*0.36,size*0.56,size*0.68,2,fill=1,stroke=0)
    c.setFillColor(col)
    c.roundRect(cx-size*0.13,cy+size*0.34,size*0.26,size*0.17,3,fill=1,stroke=0)
    c.setFillColor(GR5)
    c.roundRect(cx-size*0.07,cy+size*0.38,size*0.14,size*0.09,2,fill=1,stroke=0)
    c.setStrokeColor(GR5); c.setLineWidth(0.6)
    for i in range(4):
        yy=cy+size*0.1-i*size*0.14
        c.line(cx-size*0.2,yy,cx+size*0.2,yy)

def medicine_bottle(c,cx,cy,size,col):
    c.setFillColor(col)
    c.roundRect(cx-size*0.15,cy+size*0.28,size*0.3,size*0.18,2,fill=1,stroke=0)
    c.rect(cx-size*0.1,cy+size*0.2,size*0.2,size*0.12,fill=1,stroke=0)
    c.roundRect(cx-size*0.28,cy-size*0.35,size*0.56,size*0.58,4,fill=1,stroke=0)
    c.setFillColor(WH)
    c.roundRect(cx-size*0.2,cy-size*0.15,size*0.4,size*0.22,2,fill=1,stroke=0)
    cross_icon(c,cx,cy-size*0.04,size*0.13,col)

def ambulance(c,cx,cy,size,col):
    c.setFillColor(col)
    c.roundRect(cx-size*0.45,cy-size*0.2,size*0.9,size*0.4,3,fill=1,stroke=0)
    c.roundRect(cx+size*0.15,cy,size*0.25,size*0.28,3,fill=1,stroke=0)
    c.setFillColor(HexColor('#A8D8EA'))
    c.roundRect(cx-size*0.38,cy+size*0.04,size*0.48,size*0.22,2,fill=1,stroke=0)
    c.roundRect(cx+size*0.18,cy+size*0.04,size*0.18,size*0.2,2,fill=1,stroke=0)
    c.setFillColor(GR2)
    c.circle(cx-size*0.24,cy-size*0.22,size*0.1,fill=1,stroke=0)
    c.circle(cx+size*0.24,cy-size*0.22,size*0.1,fill=1,stroke=0)
    c.setFillColor(WH)
    cross_icon(c,cx-size*0.08,cy+size*0.1,size*0.22,WH)


# ── PORTADA ──────────────────────────────────────────────────
def draw_cover(c):
    # Fondo degradado simulado
    for i in range(40):
        t=i/40
        col=HexColor('#{:02X}{:02X}{:02X}'.format(
            int(0xE9+(0xC2-0xE9)*t), int(0x1E+(0x18-0x1E)*t), int(0x8C+(0x5B-0x8C)*t)))
        fb(c,0,PH*i/40,PW,PH/40+1,col)
    # Puntos decorativos en fondo
    for row in range(12):
        for col_i in range(8):
            cx2=PW*col_i/7; cy2=PH*row/11
            c.setFillColor(HexColor('#FFFFFF22'))
            c.circle(cx2,cy2,2,fill=1,stroke=0)
    # Iconos dispersos en portada
    icons_data=[
        (stethoscope, 0.12,0.82,18,WH),
        (thermometer,  0.85,0.78,15,PK4),
        (syringe,      0.18,0.65,16,PK4),
        (clipboard,    0.82,0.60,16,WH),
        (medicine_bottle, 0.10,0.42,14,PK4),
        (ambulance,    0.80,0.25,20,WH),
        (stethoscope,  0.88,0.87,12,PK5),
        (thermometer,  0.06,0.22,12,WH),
        (clipboard,    0.78,0.42,12,PK4),
        (medicine_bottle,0.92,0.50,11,PK5),
    ]
    for fn,rx,ry,sz,col in icons_data:
        fn(c,PW*rx,PH*ry,sz,col)
    # Corazones
    for rx,ry,sz in [(0.25,0.88,8),(0.70,0.85,10),(0.40,0.72,7),
                     (0.60,0.30,8),(0.20,0.18,9),(0.75,0.15,7)]:
        heart(c,PW*rx,PH*ry,sz,WH)
    # Cruces médicas
    for rx,ry,sz in [(0.50,0.88,10),(0.15,0.55,8),(0.85,0.45,8),(0.45,0.20,9)]:
        cross_icon(c,PW*rx,PH*ry,sz,PK4)
    # ECG en franja decorativa
    fb(c,0,PH*0.36,PW,2*mm,HexColor('#FFFFFF33'))
    ecg_line(c,M,PH*0.37,PW-2*M,10*mm,WH,1.5)

    # Caja central blanca
    bx=M; bw=PW-2*M; bh=PH*0.30; by=PH*0.38
    rr(c,bx,by,bw,bh,10,fc=WH)
    # Sombra
    c.setFillColor(HexColor('#00000018'))
    c.roundRect(bx+3,by-3,bw,bh,10,fill=1,stroke=0)
    rr(c,bx,by,bw,bh,10,fc=WH)

    # ECG dentro de la caja
    ecg_line(c,bx+10*mm,by+bh*0.72,bw-20*mm,12*mm,PK3,1.8)
    heart(c,bx+bw/2,by+bh*0.88,10,PK2)

    # Título
    tx(c,'Pflege Planer',PW/2,by+bh*0.60,28,B,PK1,'c')
    tx(c,'2026',PW/2,by+bh*0.28,48,B,PK2,'c')
    # Línea decorativa
    ln(c,bx+20*mm,by+bh*0.22,bx+bw-20*mm,by+bh*0.22,PK3,1)

    # Subtítulo abajo del cuadro
    tx(c,'Für Pflegeprofis mit Herz',PW/2,by-8*mm,10,RI,WH,'c')
    tx(c,'Dein persönlicher Begleiter durch das Jahr',PW/2,by-14*mm,8,R,PK4,'c')

    # Corazones y cruces en bordes del cuadro
    for rx in [0.12,0.88]:
        heart(c,PW*rx,by+bh*0.5,7,PK2)
    for rx in [0.25,0.75]:
        cross_icon(c,PW*rx,by-4*mm,6,PK4)

    # Barra inferior
    fb(c,0,0,PW,M*0.8,PK1)
    tx(c,'♥  Krankenpflege  ♥  Gesundheit  ♥  Fürsorge  ♥',PW/2,3*mm,7,R,WH,'c')
    c.showPage()

# ── CONTRAPORTADA ────────────────────────────────────────────
def draw_back_cover(c):
    fb(c,0,0,PW,PH,PK5)
    # Patrón de puntos
    for row in range(20):
        for col_i in range(15):
            c.setFillColor(PK3)
            c.circle(col_i*PW/14,row*PH/19,1.2,fill=1,stroke=0)
    # Caja central
    bx=M; bw=PW-2*M
    rr(c,bx,PH*0.3,bw,PH*0.4,10,fc=WH)
    heart(c,PW/2,PH*0.75,16,PK2)
    tx(c,'Danke für deine',PW/2,PH*0.62,14,B,PK1,'c')
    tx(c,'unermüdliche Fürsorge.',PW/2,PH*0.54,14,B,PK1,'c')
    tx(c,'Du machst täglich einen Unterschied –',PW/2,PH*0.44,9,R,GR3,'c')
    tx(c,'in jedem Leben, das du berührst.',PW/2,PH*0.39,9,R,GR3,'c')
    ln(c,bx+15*mm,PH*0.36,bx+bw-15*mm,PH*0.36,PK3,0.8)
    tx(c,'Pflege Planer 2026',PW/2,PH*0.31,8,R,GR4,'c')
    # Iconos abajo
    for rx,fn,sz in [(0.2,stethoscope,14),(0.5,heart,10),(0.8,clipboard,14)]:
        fn(c,PW*rx,PH*0.2,sz,PK3) if fn!=heart else fn(c,PW*rx,PH*0.2,sz,PK3)
    fb(c,0,0,PW,M*0.8,PK1)
    tx(c,'♥  Mit Liebe gepflegt  ♥',PW/2,3*mm,8,R,WH,'c')
    c.showPage()

# ── INTRO ────────────────────────────────────────────────────
def draw_intro(c):
    fb(c,0,0,PW,PH,WH)
    fb(c,0,PH-22*mm,PW,22*mm,PK2)
    heart(c,PW/2,PH-11*mm,10,WH)
    tx(c,'Wie nutze ich diesen Planer?',PW/2,PH-18*mm,14,B,WH,'c')
    y=PH-35*mm
    sections=[
        ('📅 Jahres- & Monatsübersicht',
         'Behalte alle wichtigen Termine, Urlaube und Dienstzeiten im Blick.'),
        ('🗓 Wochenplaner (Mo–So)',
         'Plane jeden Tag mit Dienstart, Prioritäten und Pflegenotizen.'),
        ('💊 Medikamenten- & Patientenseiten',
         'Dokumentiere Medikamente, Vitalzeichen und Patienteninfos.'),
        ('🔄 Dienstplan-Tracker',
         'Trage FD (Frühdienst), SD (Spätdienst), ND (Nachtdienst),\nU (Urlaub) und K (Krank) ein.'),
        ('📋 Übergabeprotokoll',
         'Strukturierte Notizen für eine reibungslose Übergabe.'),
        ('📞 Kontakte & Referenzwerte',
         'Wichtige Nummern und medizinische Normalwerte immer griffbereit.'),
    ]
    for title,desc in sections:
        rr(c,M,y-18*mm,PW-2*M,16*mm,4,fc=PK6,sc=PK4,sw=0.5)
        tx(c,title,M+4*mm,y-6*mm,9,B,PK1)
        tx(c,desc,M+4*mm,y-13*mm,8,R,GR3)
        y-=21*mm
    # Leyenda de iconos
    y-=5*mm
    rr(c,M,y-18*mm,PW-2*M,16*mm,4,fc=TL5,sc=TL3,sw=0.5)
    tx(c,'Dienstarten-Legende:',M+4*mm,y-5*mm,9,B,TL1)
    for i,(abbr,full) in enumerate([('FD','Frühdienst 06–14 Uhr'),('SD','Spätdienst 14–22 Uhr'),
                                     ('ND','Nachtdienst 22–06 Uhr'),('U','Urlaub'),('K','Krank'),('F','Frei')]):
        col_x=M+4*mm+(i%3)*38*mm; row_y=y-10*mm-int(i/3)*7*mm
        rr(c,col_x,row_y,7*mm,5*mm,2,fc=TL2)
        tx(c,abbr,col_x+3.5*mm,row_y+1*mm,7,B,WH,'c')
        tx(c,full,col_x+9*mm,row_y+1*mm,7,R,GR2)
    fb(c,0,0,PW,8*mm,PK2)
    tx(c,'♥  Viel Erfolg und Freude bei der Arbeit!  ♥',PW/2,2.5*mm,7,R,WH,'c')
    c.showPage()

# ── JAHRESÜBERSICHT (2 páginas) ──────────────────────────────
def draw_annual_page(c,months):
    fb(c,0,0,PW,PH,GR6)
    fb(c,0,PH-16*mm,PW,16*mm,PK1)
    tx(c,'Jahresübersicht 2026',PW/2,PH-10*mm,14,B,WH,'c')
    cols=3; rows=2
    mw=(PW-2*M-cols*3*mm)/cols; mh=(PH-2*M-18*mm-rows*4*mm)/rows
    for idx,mo in enumerate(months):
        col_i=idx%cols; row_i=idx//cols
        mx=M+col_i*(mw+3*mm); my=PH-M-18*mm-row_i*(mh+4*mm)-mh
        mc,mbg=MONTH_COL[mo-1]
        rr(c,mx,my,mw,mh,4,fc=WH,sc=GR5,sw=0.5)
        # Encabezado mes
        fb(c,mx,my+mh-9*mm,mw,9*mm,mc)
        c.setFillColor(mc); c.roundRect(mx,my+mh-9*mm,mw,9*mm,4,fill=1,stroke=0)
        tx(c,MONATE[mo-1],mx+mw/2,my+mh-7*mm,8,B,WH,'c')
        # Días de la semana
        dw=mw/7
        for di,dk in enumerate(TAGE_K):
            col_x=mx+di*dw
            fc2=PK5 if di>=5 else GR6
            fb(c,col_x,my+mh-16*mm,dw,7*mm,fc2)
            tx(c,dk,col_x+dw/2,my+mh-13.5*mm,5.5,B,PK1 if di<5 else GR3,'c')
        # Calendario
        first_wd=date(2026,mo,1).weekday()
        num_days=calendar.monthrange(2026,mo)[1]
        cell_w=mw/7; cell_h=(mh-16*mm)/6
        for day in range(1,num_days+1):
            wd=(first_wd+day-1)%7
            week_row=(first_wd+day-1)//7
            cx2=mx+wd*cell_w; cy2=my+mh-16*mm-(week_row+1)*cell_h
            d=date(2026,mo,day)
            if d in FEIERTAGE:
                fb(c,cx2+0.5,cy2+0.5,cell_w-1,cell_h-1,YL2)
            elif wd>=5:
                fb(c,cx2+0.5,cy2+0.5,cell_w-1,cell_h-1,PK6)
            tx(c,str(day),cx2+cell_w/2,cy2+cell_h*0.35,5.5,R,GR3,'c')
    fb(c,0,0,PW,7*mm,PK1)
    tx(c,'* Gelb = Feiertag  |  Rosa = Wochenende',PW/2,2*mm,6,R,WH,'c')
    c.showPage()


# ── PÁGINA MENSUAL (calendario + objetivos) ──────────────────
def draw_month_pages(c, mo):
    mc, mbg = MONTH_COL[mo-1]
    # ── PÁGINA 1: Calendario mensual ─────────────────────────
    fb(c,0,0,PW,PH,mbg)
    # Header
    fb(c,0,PH-28*mm,PW,28*mm,mc)
    heart(c,PW*0.1,PH-14*mm,9,WH)
    cross_icon(c,PW*0.9,PH-14*mm,9,WH)
    ecg_line(c,M,PH-10*mm,PW-2*M,6*mm,WH,1.2)
    tx(c,MONATE[mo-1].upper(),PW/2,PH-18*mm,22,B,WH,'c')
    tx(c,'2026',PW/2,PH-24.5*mm,10,R,WH,'c')

    cal_top=PH-30*mm; cal_bot=10*mm
    cal_h=cal_top-cal_bot; row_h=cal_h/7
    dw=(PW-2*M)/7

    # Cabeceras días
    for di,dk in enumerate(TAGE_K):
        cx2=M+di*dw
        fc2=PK4 if di>=5 else mc
        fb(c,cx2,cal_top-row_h,dw,row_h,fc2)
        tx(c,dk,cx2+dw/2,cal_top-row_h+3*mm,9,B,WH,'c')

    # Celdas del calendario
    first_wd=date(2026,mo,1).weekday()
    num_days=calendar.monthrange(2026,mo)[1]
    for day in range(1,num_days+1):
        wd=(first_wd+day-1)%7
        week_row=(first_wd+day-1)//7
        cx2=M+wd*dw; cy2=cal_top-row_h-(week_row+1)*row_h
        d=date(2026,mo,day)
        # Color fondo celda
        if d in FEIERTAGE: bg=YL2
        elif wd>=5: bg=PK5
        else: bg=WH
        fb(c,cx2+0.5,cy2+0.5,dw-1,row_h-1,bg)
        ln(c,cx2,cy2,cx2+dw,cy2,GR5,0.3)
        ln(c,cx2,cy2+row_h,cx2+dw,cy2+row_h,GR5,0.3)
        # Número del día
        num_col=PK1 if wd>=5 else (YL if d in FEIERTAGE else mc)
        tx(c,str(day),cx2+dw-3*mm,cy2+row_h-5.5*mm,8,B,num_col,'r')
        # Festivo label
        if d in FEIERTAGE:
            tx(c,FEIERTAGE[d],cx2+2,cy2+2,5,R,GR3)
        # Líneas para notas dentro de la celda
        for li in range(2):
            ly=cy2+3*mm+li*4.5*mm
            if ly < cy2+row_h-7*mm:
                ln(c,cx2+2,ly,cx2+dw-2,ly,GR5,0.25)
    fb(c,0,0,PW,9*mm,mc)
    tx(c,'♥  '+MONAT_ZITATE[mo-1],PW/2,3*mm,7,RI,WH,'c')
    c.showPage()

    # ── PÁGINA 2: Objetivos + Dienstplan ─────────────────────
    fb(c,0,0,PW,PH,WH)
    fb(c,0,PH-16*mm,PW,16*mm,mc)
    tx(c,MONATE[mo-1]+' 2026 – Monatsplanung',PW/2,PH-11*mm,12,B,WH,'c')

    y=PH-20*mm
    # Monatsziele
    rr(c,M,y-42*mm,PW-2*M,40*mm,4,fc=mbg,sc=mc,sw=0.7)
    tx(c,'Monatsziele',M+4*mm,y-6*mm,10,B,mc)
    for i in range(4):
        gy=y-12*mm-i*7.5*mm
        chk(c,M+4*mm,gy,3.5*mm,mc)
        ln(c,M+10*mm,gy+1.5*mm,PW-M-4*mm,gy+1.5*mm,GR4,0.4)
    y-=46*mm

    # Dienstplan del mes (tabla)
    rr(c,M,y-68*mm,PW-2*M,66*mm,4,fc=GR6,sc=GR4,sw=0.5)
    tx(c,'Dienstplan '+MONATE[mo-1],M+4*mm,y-5*mm,10,B,mc)
    num_days2=calendar.monthrange(2026,mo)[1]
    cols_per_row=16; row_h2=7.5*mm
    tw=PW-2*M-8*mm; cw=tw/cols_per_row
    for row in range(2):
        start=row*cols_per_row+1; end=min((row+1)*cols_per_row,num_days2)+1
        ry=y-12*mm-row*16*mm
        for day in range(start,end):
            dx=M+4*mm+(day-start)*cw
            d=date(2026,mo,day)
            wd2=d.weekday()
            dg=PK5 if wd2>=5 else (YL2 if d in FEIERTAGE else WH)
            fb(c,dx,ry-row_h2,cw-0.5,row_h2-0.5,dg)
            ln(c,dx,ry,dx,ry-row_h2,GR4,0.3)
            tx(c,str(day),dx+cw/2,ry-4*mm,6,B,mc,'c')
            tx(c,TAGE_K[wd2],dx+cw/2,ry-7.5*mm+1.5*mm,5,R,GR4,'c')
    y-=72*mm

    # Wichtige Termine
    rr(c,M,y-38*mm,(PW-2*M)*0.48,36*mm,4,fc=mbg,sc=mc,sw=0.7)
    tx(c,'Wichtige Termine',M+4*mm,y-6*mm,9,B,mc)
    for i in range(4):
        ty=y-12*mm-i*6*mm
        tx(c,'__.__:',M+4*mm,ty,7,R,GR3)
        ln(c,M+18*mm,ty,M+(PW-2*M)*0.48-3*mm,ty,GR4,0.35)

    # Notizen del mes
    nx=M+(PW-2*M)*0.52
    rr(c,nx,y-38*mm,(PW-2*M)*0.48,36*mm,4,fc=GR6,sc=GR4,sw=0.5)
    tx(c,'Monatsnotizen',nx+4*mm,y-6*mm,9,B,mc)
    draw_lines(c,nx+3*mm,y-34*mm,(PW-2*M)*0.48-6*mm,5,6*mm,GR4)

    fb(c,0,0,PW,9*mm,mc)
    tx(c,'♥  '+MONATE[mo-1]+' 2026',PW/2,3*mm,8,R,WH,'c')
    c.showPage()


# ── DÍA INDIVIDUAL (sección dentro del wochenplaner) ─────────
def draw_day_section(c, d, x, y, w, h, mc):
    wd=d.weekday()
    is_we=wd>=5; is_ft=d in FEIERTAGE
    bg=PK5 if (is_we or is_ft) else WH
    sc2=PK3 if (is_we or is_ft) else GR5
    rr(c,x,y,w,h,4,fc=bg,sc=sc2,sw=0.4)
    # Header del día
    hh=10*mm
    day_col=PK1 if is_we else (YL if is_ft else mc)
    rr(c,x,y+h-hh,w,hh,4,fc=day_col)
    tx(c,TAGE_L[wd],x+3*mm,y+h-hh+2.8*mm,8.5,B,WH)
    ds=FEIERTAGE.get(d,'')
    date_str=f'{d.day:02d}.{d.month:02d}.'
    tx(c, (date_str+' '+ds) if ds else date_str, x+w-3*mm,y+h-hh+2.8*mm,7.5,R,WH,'r')
    # Dienst checkboxes
    dy=y+h-hh-8.5*mm
    tx(c,'Dienst:',x+2.5*mm,dy+1.5*mm,6.5,B,GR3)
    for i,(abbr,dcol) in enumerate([('FD',TL2),('SD',PU2),('ND',PK1),('U',YL),('K',RD),('F',TL3)]):
        cx2=x+16*mm+i*12.5*mm
        rr(c,cx2,dy,7*mm,5.5*mm,2,sc=dcol,sw=0.6)
        tx(c,abbr,cx2+3.5*mm,dy+1.2*mm,6,B,dcol,'c')
    # Prioritäten
    py=dy-3*mm
    tx(c,'Prioritäten:',x+2.5*mm,py-1.5*mm,7,B,mc)
    for i in range(3):
        iy=py-7*mm-i*6.5*mm
        chk(c,x+2.5*mm,iy,4*mm,mc)
        ln(c,x+8*mm,iy+2*mm,x+w-2.5*mm,iy+2*mm,GR4,0.35)
    # Pflegenotizen
    ny=py-7*mm-3*6.5*mm-3*mm
    tx(c,'Pflegenotizen:',x+2.5*mm,ny,7,B,mc)
    available=ny-y-2*mm
    n_lines=max(1,int(available/5.5*mm))
    draw_lines(c,x+2.5*mm,y+2*mm,w-5*mm,n_lines,5.5*mm,GR4)

# ── WOCHENPLANER IZQUIERDA (Lun–Mié) ─────────────────────────
def draw_week_left(c, week_mon, mo, kw_num, q_idx):
    mc,mbg=MONTH_COL[mo-1]
    fb(c,0,0,PW,PH,mbg)
    # Header
    fb(c,0,PH-14*mm,PW,14*mm,mc)
    wed=week_mon+timedelta(days=6)
    wk_str=f'KW {kw_num:02d}  |  {week_mon.day:02d}.{week_mon.month:02d}. – {wed.day:02d}.{wed.month:02d}.{wed.year}'
    tx(c,wk_str,PW/2,PH-9.5*mm,9,B,WH,'c')
    tx(c,MONATE[mo-1]+' 2026',PW/2,PH-13.5*mm,6,R,WH,'c')
    # Franja mini dienstplan
    fb(c,0,PH-23*mm,PW,9*mm,WH)
    ln(c,0,PH-23*mm,PW,PH-23*mm,GR5,0.5)
    tx(c,'Dienstplan:',M,PH-19.5*mm,6.5,B,mc)
    for i in range(7):
        d2=week_mon+timedelta(days=i)
        dx=M+22*mm+i*((PW-M-25*mm)/7)
        fc2=PK4 if d2.weekday()>=5 else mbg
        rr(c,dx,PH-22*mm,(PW-M-25*mm)/7-1,7*mm,2,fc=fc2,sc=GR4,sw=0.3)
        tx(c,TAGE_K[i],dx+((PW-M-25*mm)/7)/2,PH-18.5*mm,5.5,B,mc,'c')
        tx(c,f'{d2.day:02d}.{d2.month:02d}.',dx+((PW-M-25*mm)/7)/2,PH-21.5*mm,4.5,R,GR3,'c')
    # 3 días: Lun, Mar, Mié
    avail_h=PH-23*mm-M
    day_h=(avail_h-3*mm)/3
    for i,offset in enumerate([0,1,2]):
        d2=week_mon+timedelta(days=offset)
        dy=M+avail_h-(i+1)*day_h-i*1*mm
        draw_day_section(c,d2,M,dy,PW-2*M,day_h-1*mm,mc)
    fb(c,0,0,PW,7*mm,mc)
    tx(c,'♥  '+WOCHEN_ZITATE[q_idx%len(WOCHEN_ZITATE)],PW/2,2*mm,6.5,RI,WH,'c')
    c.showPage()

# ── WOCHENPLANER DERECHA (Jue–Dom + notas) ───────────────────
def draw_week_right(c, week_mon, mo, kw_num, q_idx):
    mc,mbg=MONTH_COL[mo-1]
    fb(c,0,0,PW,PH,mbg)
    fb(c,0,PH-14*mm,PW,14*mm,mc)
    tx(c,'KW '+str(kw_num).zfill(2)+'  –  Wochenmitte & Wochenende',PW/2,PH-9.5*mm,9,B,WH,'c')
    tx(c,MONATE[mo-1]+' 2026',PW/2,PH-13.5*mm,6,R,WH,'c')

    avail_h=PH-14*mm-M
    # Jue y Vie: secciones grandes, Sáb/Dom medianas
    big_h=avail_h*0.28; small_h=avail_h*0.17
    notes_h=avail_h-2*big_h-2*small_h-4*mm

    positions=[
        (week_mon+timedelta(days=3), big_h),
        (week_mon+timedelta(days=4), big_h),
        (week_mon+timedelta(days=5), small_h),
        (week_mon+timedelta(days=6), small_h),
    ]
    cur_y=M
    for i,(d2,dh) in enumerate(reversed(positions)):
        draw_day_section(c,d2,M,cur_y,PW-2*M,dh-1*mm,mc)
        cur_y+=dh

    # Caja Wochenziele + Übergabe
    wx=M; ww=(PW-2*M)*0.48; wy=cur_y+1*mm
    rr(c,wx,wy,ww,notes_h-1*mm,4,fc=PK6 if mc==PK2 or mc==PK1 else mbg,sc=mc,sw=0.7)
    tx(c,'Wochenziele',wx+3*mm,wy+notes_h-6*mm,8,B,mc)
    for i in range(3):
        gy=wy+notes_h-12*mm-i*8*mm
        chk(c,wx+3*mm,gy,4*mm,mc)
        ln(c,wx+9*mm,gy+2*mm,wx+ww-3*mm,gy+2*mm,GR4,0.35)

    ux=M+(PW-2*M)*0.52; uw=(PW-2*M)*0.48
    rr(c,ux,wy,uw,notes_h-1*mm,4,fc=GR6,sc=GR4,sw=0.5)
    tx(c,'Übergabe-Notizen',ux+3*mm,wy+notes_h-6*mm,8,B,mc)
    draw_lines(c,ux+3*mm,wy+2*mm,uw-6*mm,int((notes_h-10*mm)/5.5*mm),5.5*mm,GR4)

    fb(c,0,0,PW,7*mm,mc)
    tx(c,'♥  '+WOCHEN_ZITATE[(q_idx+1)%len(WOCHEN_ZITATE)],PW/2,2*mm,6.5,RI,WH,'c')
    c.showPage()

# ── SEMANAS DEL MES ──────────────────────────────────────────
def get_weeks_for_month(mo):
    """Devuelve los lunes de las semanas que pertenecen al mes"""
    d=date(2026,mo,1)
    d-=timedelta(days=d.weekday())  # Retrocede al lunes
    weeks=[]
    num_days=calendar.monthrange(2026,mo)[1]
    last_day=date(2026,mo,num_days)
    while d<=last_day:
        weeks.append(d)
        d+=timedelta(weeks=1)
    return weeks

def iso_week(d):
    return d.isocalendar()[1]


# ── PÁGINAS ESPECIALES DE ENFERMERÍA ─────────────────────────
def draw_patient_list(c):
    for pg in range(2):
        fb(c,0,0,PW,PH,WH)
        fb(c,0,PH-16*mm,PW,16*mm,TL2)
        clipboard(c,PW*0.12,PH-8*mm,12,WH)
        tx(c,'Patientenliste',PW/2,PH-11*mm,13,B,WH,'c')
        tx(c,f'Seite {pg+1}/2  –  Dokumentation & Pflegeplanung',PW/2,PH-14.5*mm,7,R,WH,'c')
        headers=['Zi.','Name','Diagnose','Medikamente / Besonderheiten','Kontrolle']
        widths=[8*mm,28*mm,32*mm,65*mm,17*mm]; tw=sum(widths)
        sx=M; sy=PH-22*mm; rh=11*mm
        # Cabecera tabla
        x2=sx
        for i,(h2,w2) in enumerate(zip(headers,widths)):
            fb(c,x2,sy,w2,rh,TL2); tx(c,h2,x2+2,sy+3.5*mm,6.5,B,WH); x2+=w2
        for row in range(9):
            ry=sy-(row+1)*rh
            bg=TL5 if row%2==0 else WH
            x2=sx
            for i,w2 in enumerate(widths):
                fb(c,x2,ry,w2,rh,bg)
                ln(c,x2,ry,x2,ry+rh,GR5,0.3)
                ln(c,x2,ry,x2+w2,ry,GR5,0.3)
                x2+=w2
            ln(c,sx,ry,sx+tw,ry,GR4,0.4)
        ln(c,sx,sy-9*rh,sx+tw,sy-9*rh,GR4,0.5)
        for i,w2 in enumerate(widths):
            ln(c,sx,sy,sx,sy+rh,GR4,0.5); sx+=w2
        # Leyenda
        y2=sy-9*rh-6*mm
        rr(c,M,y2-14*mm,PW-2*M,13*mm,3,fc=TL5,sc=TL3,sw=0.5)
        tx(c,'Legende: Zi. = Zimmernummer  |  Dokumentation täglich aktualisieren',
           M+3*mm,y2-5*mm,7,R,TL1)
        tx(c,'Änderungen sofort an nachfolgende Schicht weitergeben!',
           M+3*mm,y2-10*mm,7,B,TL1)
        fb(c,0,0,PW,7*mm,TL2)
        tx(c,'♥  Sorgfältige Dokumentation schützt Patienten und Pflegepersonal',PW/2,2*mm,6.5,R,WH,'c')
        c.showPage()

def draw_medication_plan(c):
    fb(c,0,0,PW,PH,WH)
    fb(c,0,PH-16*mm,PW,16*mm,PU2)
    medicine_bottle(c,PW*0.12,PH-8*mm,12,WH)
    tx(c,'Medikamentenplan',PW/2,PH-11*mm,13,B,WH,'c')
    tx(c,'Verabreichungsprotokoll – Woche vom ___.___._____ bis ___.___._____',PW/2,PH-14.5*mm,7,R,WH,'c')
    # Tabla de medicamentos
    times=['06:00','08:00','10:00','12:00','14:00','16:00','18:00','20:00','22:00','00:00']
    days=['Mo','Di','Mi','Do','Fr','Sa','So']
    sx=M; sy=PH-22*mm; col_w=(PW-2*M-30*mm)/7; rh=9*mm; nc=30*mm
    # Encabezados
    fb(c,sx,sy,nc,rh,PU2); tx(c,'Medikament / Zeit',sx+2,sy+3*mm,6.5,B,WH)
    for i,d in enumerate(days):
        dx=sx+nc+i*col_w
        bg=PK4 if i>=5 else PU3
        fb(c,dx,sy,col_w,rh,bg)
        tx(c,d,dx+col_w/2,sy+3*mm,7,B,PU1,'c')
    # Filas de tiempo
    for ri,t in enumerate(times):
        ry=sy-(ri+1)*rh
        bg=PU5 if ri%2==0 else WH
        fb(c,sx,ry,nc,rh,PU3); tx(c,t,sx+2,ry+3*mm,7,B,PU1)
        for ci in range(7):
            dx=sx+nc+ci*col_w
            fb(c,dx,ry,col_w,rh,bg)
            ln(c,dx,ry,dx,ry+rh,GR5,0.3)
        ln(c,sx,ry,sx+(nc+7*col_w),ry,GR4,0.35)
    sy2=sy-11*rh-5*mm
    rr(c,M,sy2-20*mm,PW-2*M,18*mm,3,fc=PU5,sc=PU3,sw=0.5)
    tx(c,'Wichtige Hinweise:',M+3*mm,sy2-5*mm,8,B,PU1)
    for i,note in enumerate(['Allergien prüfen vor jeder Gabe','5R-Regel: Richtiger Patient, Medikament, Dosis, Zeit, Applikationsweg',
                              'Unerwünschte Reaktionen sofort dokumentieren und melden']):
        tx(c,f'• {note}',M+3*mm,sy2-10*mm-i*5*mm,6.5,R,PU2)
    fb(c,0,0,PW,7*mm,PU2)
    tx(c,'♥  5R-Regel einhalten – für die Sicherheit jedes Patienten',PW/2,2*mm,6.5,R,WH,'c')
    c.showPage()

def draw_vitals_page(c):
    fb(c,0,0,PW,PH,WH)
    fb(c,0,PH-16*mm,PW,16*mm,TL1)
    thermometer(c,PW*0.12,PH-8*mm,12,WH)
    tx(c,'Vitalzeichen-Protokoll',PW/2,PH-11*mm,13,B,WH,'c')
    tx(c,'Woche vom ___.___._____ bis ___.___._____ | Patient: _______________________',PW/2,PH-14.5*mm,6.5,R,WH,'c')
    headers=['Datum/Zeit','Blutdruck','Puls','Temp.','SpO2','Atemfr.','Blutzucker','Schmerz','Kürzel']
    widths=[18*mm,20*mm,13*mm,13*mm,12*mm,13*mm,18*mm,14*mm,10*mm]
    sx=M; sy=PH-22*mm; rh=8.5*mm
    x2=sx
    for h2,w2 in zip(headers,widths):
        fb(c,x2,sy,w2,rh,TL1)
        tx(c,h2,x2+1,sy+2.5*mm,5.5,B,WH)
        x2+=w2
    for row in range(16):
        ry=sy-(row+1)*rh
        bg=TL5 if row%2==0 else WH
        x2=sx
        for w2 in widths:
            fb(c,x2,ry,w2,rh,bg)
            ln(c,x2,ry,x2,ry+rh,GR5,0.3)
            x2+=w2
        ln(c,sx,ry,x2,ry,GR4,0.35)
    y2=sy-17*rh-5*mm
    rr(c,M,y2-22*mm,PW-2*M,20*mm,3,fc=TL5,sc=TL3,sw=0.5)
    tx(c,'Normalwerte Erwachsene:',M+3*mm,y2-5*mm,8,B,TL1)
    norms=[('Blutdruck:','120/80 mmHg'),('Puls:','60–100/min'),('Temperatur:','36,1–37,2 °C'),
           ('SpO2:','>95 %'),('Atemfrequenz:','12–18/min'),('Blutzucker (nüchtern):','70–100 mg/dl')]
    for i,(k,v) in enumerate(norms):
        col_i=i%3; row_i=i//3
        nx=M+3*mm+col_i*52*mm; ny=y2-11*mm-row_i*5.5*mm
        tx(c,k,nx,ny,6.5,B,TL1); tx(c,v,nx+22*mm,ny,6.5,R,GR2)
    fb(c,0,0,PW,7*mm,TL1)
    tx(c,'♥  Regelmäßige Kontrolle schützt und sichert die Pflegequalität',PW/2,2*mm,6.5,R,WH,'c')
    c.showPage()

def draw_handover_page(c):
    for pg in range(2):
        fb(c,0,0,PW,PH,WH)
        fb(c,0,PH-16*mm,PW,16*mm,PK1)
        tx(c,'Übergabeprotokoll',PW/2,PH-11*mm,13,B,WH,'c')
        tx(c,f'Datum: ___.___._____  |  Dienst: FD □  SD □  ND □  |  Seite {pg+1}',PW/2,PH-14.5*mm,7,R,WH,'c')
        sections=[
            ('Patientenzustand & Besonderheiten','Aktuelle Situation, Veränderungen, neue Anordnungen:',7),
            ('Medikamente & Infusionen','Laufende Infusionen, Injektionen, Änderungen:',5),
            ('Offene Aufgaben','Noch zu erledigen, dringende Maßnahmen:',5),
            ('Wunden & Verbände','Wundstatus, letzte Verbandswechsel, nächste Termine:',4),
            ('Labor & Untersuchungen','Erwartete Ergebnisse, angeordnete Maßnahmen:',4),
            ('Notfälle & Zwischenfälle','Besondere Vorkommnisse während des Dienstes:',4),
        ]
        y=PH-20*mm
        for title,hint,nlines in sections:
            bh=8*mm+nlines*5.5*mm
            if y-bh<10*mm: break
            rr(c,M,y-bh,PW-2*M,bh-1*mm,3,sc=PK3,sw=0.5)
            fb(c,M,y-8*mm,PW-2*M,7*mm,PK5)
            tx(c,title,M+3*mm,y-6.5*mm,8,B,PK1)
            tx(c,hint,M+3*mm,y-bh+2*mm,6.5,R,GR4)
            draw_lines(c,M+3*mm,y-bh+7.5*mm,PW-2*M-6*mm,nlines,5.5*mm,GR4)
            y-=bh+2*mm
        fb(c,0,0,PW,7*mm,PK1)
        tx(c,'♥  Klare Übergabe schützt Patienten und entlastet das Team',PW/2,2*mm,6.5,R,WH,'c')
        c.showPage()

def draw_contacts_page(c):
    fb(c,0,0,PW,PH,WH)
    fb(c,0,PH-16*mm,PW,16*mm,PK2)
    tx(c,'Wichtige Kontakte & Telefonnummern',PW/2,PH-11*mm,12,B,WH,'c')
    tx(c,'Station / Einrichtung: ___________________________________',PW/2,PH-14.5*mm,7,R,WH,'c')
    sections=[
        ('Interne Nummern',[
            'Stationsleitung:','Arztbereitschaft:','Apotheke:','Labor:',
            'Radiologie:','OP-Saal:','Intensivstation:','Pforte/Empfang:',
        ]),
        ('Externe Notfallnummern',[
            'Rettungsdienst: 112','Polizei: 110','Giftnotruf Berlin: 030 19240',
            'Kindernotaufnahme:','Bereitschaftsarzt KV: 116117','Notaufnahme:',
        ]),
        ('Kollegen & Ansprechpartner',[
            'Name:            Tel:','Name:            Tel:','Name:            Tel:',
            'Name:            Tel:','Name:            Tel:','Name:            Tel:',
        ]),
    ]
    y=PH-20*mm
    for title,items in sections:
        bh=8*mm+len(items)*7.5*mm
        mc2,mbg2=[(PK2,PK6),(TL2,TL5),(PU2,PU4)][ sections.index((title,items)) ]
        rr(c,M,y-bh,PW-2*M,bh,4,fc=mbg2,sc=mc2,sw=0.6)
        fb(c,M,y-8*mm,PW-2*M,7*mm,mc2)
        tx(c,title,M+3*mm,y-6*mm,9,B,WH)
        for i,item in enumerate(items):
            iy=y-11*mm-i*7.5*mm
            tx(c,'•',M+3*mm,iy,8,B,mc2)
            tx(c,item,M+7*mm,iy,8,R,GR2)
            ln(c,M+7*mm,iy-1,PW-M-3*mm,iy-1,GR5,0.3)
        y-=bh+3*mm
    fb(c,0,0,PW,7*mm,PK2)
    tx(c,'♥  Notfallnummer 112 – immer griffbereit!',PW/2,2*mm,7,B,WH,'c')
    c.showPage()

def draw_reference_values(c):
    fb(c,0,0,PW,PH,WH)
    fb(c,0,PH-16*mm,PW,16*mm,TL2)
    tx(c,'Medizinische Referenzwerte',PW/2,PH-11*mm,13,B,WH,'c')
    tx(c,'Für den schnellen Überblick im Pflegealltag',PW/2,PH-14.5*mm,7,R,WH,'c')
    sections=[
        ('Laborwerte Blut (Normalwerte Erwachsene)',[
            ('Hämoglobin (Hb)','Frauen: 12–16 g/dl  |  Männer: 13–18 g/dl'),
            ('Hämatokrit (Hkt)','Frauen: 37–47 %  |  Männer: 40–52 %'),
            ('Leukozyten','4.000–10.000 /μl'),('Thrombozyten','150.000–400.000 /μl'),
            ('Natrium (Na+)','135–145 mmol/l'),('Kalium (K+)','3,5–5,0 mmol/l'),
            ('Kreatinin','Frauen: 0,5–0,9 mg/dl  |  Männer: 0,7–1,2 mg/dl'),
            ('GFR','>60 ml/min/1,73m²'),('CRP','<0,5 mg/dl'),
            ('Quick / INR','Quick: 70–130 %  |  INR: 0,85–1,15'),
        ]),
        ('Vitalzeichen & Normalwerte',[
            ('Blutdruck','Systolisch 100–139 mmHg  |  Diastolisch 60–89 mmHg'),
            ('Herzfrequenz','60–100 Schläge/min  (Bradykardie <60, Tachykardie >100)'),
            ('Atemfrequenz','12–18 /min  (Tachypnoe >20/min)'),
            ('Körpertemperatur','36,1–37,2 °C  (Fieber ab 38,0 °C)'),
            ('SpO2','≥95 %  (kritisch <90 %)'),
            ('Blutzucker nüchtern','70–100 mg/dl  (3,9–5,6 mmol/l)'),
            ('Blutzucker postprandial','<140 mg/dl  (<7,8 mmol/l) nach 2h'),
        ]),
    ]
    y=PH-20*mm
    for title,items in sections:
        bh=8*mm+len(items)*6.5*mm+2*mm
        mc2=TL2 if sections.index((title,items))==0 else PU2
        mbg2=TL5 if mc2==TL2 else PU4
        rr(c,M,y-bh,PW-2*M,bh,4,fc=mbg2,sc=mc2,sw=0.6)
        fb(c,M,y-8*mm,PW-2*M,7.5*mm,mc2)
        tx(c,title,M+3*mm,y-6.5*mm,8.5,B,WH)
        for i,(k,v) in enumerate(items):
            iy=y-12*mm-i*6.5*mm
            tx(c,k,M+3*mm,iy,7,B,mc2)
            tx(c,v,M+38*mm,iy,6.8,R,GR2)
            ln(c,M+3*mm,iy-1,PW-M-3*mm,iy-1,GR5,0.25)
        y-=bh+3*mm
    fb(c,0,0,PW,7*mm,TL2)
    tx(c,'♥  Werte dienen zur Orientierung – immer klinisch einschätzen!',PW/2,2*mm,6.5,R,WH,'c')
    c.showPage()

def draw_abbreviations(c):
    fb(c,0,0,PW,PH,WH)
    fb(c,0,PH-16*mm,PW,16*mm,PU2)
    tx(c,'Pflegeabkürzungen & Fachbegriffe',PW/2,PH-11*mm,12,B,WH,'c')
    tx(c,'Die wichtigsten Kürzel im deutschen Pflegealltag',PW/2,PH-14.5*mm,7,R,WH,'c')
    abbrevs=[
        ('AZ','Allgemeinzustand'),('EKG','Elektrokardiogramm'),('RR','Blutdruck (Riva-Rocci)'),
        ('HF','Herzfrequenz'),('AF','Atemfrequenz'),('BZ','Blutzucker'),
        ('IE','Internationale Einheit'),('i.v.','intravenös'),('i.m.','intramuskulär'),
        ('s.c.','subkutan'),('p.o.','per os (oral)'),('s.l.','sublingual'),
        ('NaCl','Natriumchlorid (Kochsalzlösung)'),('KCl','Kaliumchlorid'),
        ('ZVK','Zentraler Venenkatheter'),('PVK','Peripherer Venenkatheter'),
        ('DK','Dauerkatheter (Foley)'),('MS','Magensonde'),
        ('KG','Körpergewicht'),('KOF','Körperoberfläche'),
        ('p.r.n.','bei Bedarf'),('stat.','sofort/einmalig'),
        ('FD','Frühdienst'),('SD','Spätdienst'),('ND','Nachtdienst'),
        ('PDL','Pflegedienstleitung'),('WBL','Wohnbereichsleitung'),
        ('SIS','Strukturierte Informationssammlung'),('PKMS','Pflegekomplexmaßnahmen-Score'),
        ('MDK','Medizinischer Dienst der Krankenversicherung'),
        ('VAS','Visuelle Analogskala (Schmerz)'),('NRS','Numerische Rating-Skala'),
        ('BBI','Barthel-Basis-Index'),('MMS','Mini-Mental-Status'),
    ]
    cols=2; per_col=(len(abbrevs)+1)//cols
    col_w=(PW-2*M-4*mm)/cols
    for i,(abbr,full) in enumerate(abbrevs):
        col_i=i//per_col; row_i=i%per_col
        ax=M+col_i*(col_w+4*mm); ay=PH-24*mm-row_i*6.5*mm
        bg=PU5 if row_i%2==0 else WH
        fb(c,ax,ay-4*mm,col_w,6*mm,bg)
        rr(c,ax,ay-4*mm,18*mm,6*mm,2,fc=PU3)
        tx(c,abbr,ax+9*mm,ay-2.5*mm,7,B,PU1,'c')
        tx(c,full,ax+20*mm,ay-2.5*mm,7,R,GR2)
    fb(c,0,0,PW,7*mm,PU2)
    tx(c,'♥  Standardisierte Kommunikation verbessert die Patientensicherheit',PW/2,2*mm,6.5,R,WH,'c')
    c.showPage()

def draw_notes_page(c, mc, mbg, num):
    fb(c,0,0,PW,PH,mbg)
    fb(c,0,PH-14*mm,PW,14*mm,mc)
    tx(c,'Notizen',PW/2,PH-9.5*mm,13,B,WH,'c')
    for i in range(30):
        y=PH-18*mm-i*7.5*mm
        if y<12*mm: break
        ln(c,M,y,PW-M,y,GR4,0.4)
    # Puntos decorativos
    for i in range(5):
        heart(c,M+i*(PW-2*M)/4,14*mm,4,mc)
    fb(c,0,0,PW,7*mm,mc)
    tx(c,f'Notizseite {num}  ♥',PW/2,2*mm,7,R,WH,'c')
    c.showPage()


# ── FUNCIÓN PRINCIPAL ─────────────────────────────────────────
def main():
    setup_fonts()
    print('Generando Pflege Planer 2026...')
    c=rl_canvas.Canvas(OUTPUT,pagesize=(PW,PH))
    c.setTitle('Pflege Planer 2026')
    c.setAuthor('Pflege Planer')
    c.setSubject('Krankenpflege Planungstagebuch 2026')

    # 1. PORTADA
    print('  → Portada')
    draw_cover(c)

    # 2. INTRO
    print('  → Intro')
    draw_intro(c)

    # 3. JAHRESÜBERSICHT
    print('  → Jahresübersicht')
    draw_annual_page(c, list(range(1,7)))
    draw_annual_page(c, list(range(7,13)))

    # 4. MESES + SEMANAS
    q_idx=0
    for mo in range(1,13):
        print(f'  → {MONATE[mo-1]}')
        draw_month_pages(c, mo)
        weeks=get_weeks_for_month(mo)
        for wk in weeks:
            kw=iso_week(wk) if iso_week(wk)>0 else 1
            draw_week_left(c, wk, mo, kw, q_idx)
            draw_week_right(c, wk, mo, kw, q_idx)
            q_idx+=1

    # 5. PÁGINAS ESPECIALES
    print('  → Páginas especiales')
    draw_patient_list(c)
    draw_medication_plan(c)
    draw_vitals_page(c)
    draw_handover_page(c)
    draw_contacts_page(c)
    draw_reference_values(c)
    draw_abbreviations(c)

    # 6. NOTAS
    for i in range(6):
        mc2,mbg2=MONTH_COL[i*2%12]
        draw_notes_page(c, mc2, mbg2, i+1)

    # 7. CONTRAPORTADA
    print('  → Contraportada')
    draw_back_cover(c)

    c.save()
    import os
    size=os.path.getsize(OUTPUT)
    print(f'\n✓ PDF generado: {OUTPUT}')
    print(f'  Tamaño: {size/1024/1024:.1f} MB')

if __name__=='__main__':
    main()
