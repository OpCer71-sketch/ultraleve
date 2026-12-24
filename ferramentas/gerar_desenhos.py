#!/usr/bin/env python3
"""Gera os desenhos esquematicos (SVG) em desenhos/. So biblioteca padrao."""
import sys, os
from math import pi, sqrt, cos, sin, radians
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R+"/calculo")
import dimensionamento as d
class Svg:
    def __init__(s,w,h,tit,nota):
        s.w,s.h=w,h; s.o=[]; s.r(0,0,w,h,"#fff","none"); s.t(20,30,tit,18,"start",True); s.t(20,h-14,nota,12,"start",cor="#a33")
    def l(s,x1,y1,x2,y2,c="#222",e=2,tr=""): s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{e}" stroke-dasharray="{tr}"/>')
    def r(s,x,y,w,h,f="none",c="#222",e=2,rx=0): s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" stroke="{c}" stroke-width="{e}" rx="{rx}"/>')
    def c(s,x,y,r,f="none",c="#222",e=2): s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" stroke="{c}" stroke-width="{e}"/>')
    def p(s,pts,f="none",c="#222",e=2,fecha=True): s.o.append(f'<{"polygon" if fecha else "polyline"} points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="{f}" stroke="{c}" stroke-width="{e}" stroke-linejoin="round"/>')
    def t(s,x,y,t,z=13,a="middle",b=False,cor="#222"): s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" text-anchor="{a}" fill="{cor}" font-weight="{"bold" if b else "normal"}" font-family="DejaVu Sans,Arial,sans-serif">{t.replace("&","&amp;").replace("<","&lt;")}</text>')
    def seta(s,x1,y1,x2,y2,c="#1560a8",e=2):
        s.l(x1,y1,x2,y2,c,e); L=sqrt((x2-x1)**2+(y2-y1)**2); u,v=(x2-x1)/L,(y2-y1)/L
        s.p([(x2,y2),(x2-9*u+4*v,y2-9*v-4*u),(x2-9*u-4*v,y2-9*v+4*u)],c,c,1)
    def cota(s,x1,y1,x2,y2,t):
        m=((x1+x2)/2,(y1+y2)/2); s.seta(m[0],m[1],x1,y1,e=1); s.seta(m[0],m[1],x2,y2,e=1)
        s.t(m[0]+(0 if y1==y2 else 8),m[1]-6,t,12,"middle" if y1==y2 else "start",cor="#1560a8")
    def salva(s,n): open(f"{R}/desenhos/{n}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}">\n'+"\n".join(s.o)+"\n</svg>\n")
ESQ="Esquemático, sem escala de fabricação. Medidas de construção: somente as dos planos do fabricante."
def vistas():
    s=Svg(1000,1010,"1. Três vistas: célula Legal Eagle XL com motor de moto",ESQ); k=110; ox=230
    X=lambda x:ox+x*k; Y=lambda z:270-z*k      # z=0 na asa
    s.t(30,62,"VISTA LATERAL",13,"start",True)
    s.p([(X(0),Y(.04)),(X(.1),Y(.13)),(X(.45),Y(.17)),(X(1.0),Y(.10)),(X(1.397),Y(0)),(X(0),Y(-.02))],"#dbe8f5")
    up=[(-.55,-.45),(.05,-.05),(1.2,-.08),(3.45,-.62)]; lo=[(-.55,-.95),(.25,-1.2),(1.2,-1.12),(3.45,-.78)]
    for q in (up,lo): s.p([(X(a),Y(b)) for a,b in q],fecha=False,e=3)
    for a,b in ((up[0],lo[0]),(up[1],lo[1]),(up[1],lo[0]),(up[2],lo[2]),(up[2],lo[1]),(up[3],lo[3])): s.l(X(a[0]),Y(a[1]),X(b[0]),Y(b[1]))
    for x1,z1,x2,z2 in ((1.75,-.21,1.75,-1.035),(2.3,-.344,2.3,-.952),(2.9,-.488,2.9,-.863),(1.2,-1.12,1.75,-.21),(1.75,-1.035,2.3,-.344),(2.3,-.952,2.9,-.488)): s.l(X(x1),Y(z1),X(x2),Y(z2),e=1.5)
    s.p([(X(2.95),Y(-.55)),(X(3.25),Y(.12)),(X(3.6),Y(.12)),(X(3.6),Y(-.72)),(X(3.45),Y(-.72))],"#dbe8f5"); s.l(X(3.3),Y(.12),X(3.3),Y(-.62),e=1)
    s.r(X(-1.13),Y(-.5),.42*k,.48*k,"#ddd"); s.t(X(-.92),Y(-.76),"motor",12); s.r(X(-1.25),Y(-.43),.1*k,.2*k,"#bbb")
    s.p([(X(-1.31),Y(.28)),(X(-1.27),Y(-.52)),(X(-1.31),Y(-1.32)),(X(-1.35),Y(-.52))],"#b98a4a")
    for a,b in ((-.55,-.45),(-.95,-.95),(-.55,-.95)): s.l(X(-.71),Y(a),X(-.55),Y(b),e=2)
    s.r(X(2.85),Y(-.6),.75*k,6,"#9fc0e0"); s.c(X(.18),Y(-1.52),.21*k,"#eee"); s.l(X(.15),Y(-1.2),X(.18),Y(-1.52),e=4); s.c(X(3.4),Y(-1.02),.07*k,"#eee"); s.l(X(3.3),Y(-.78),X(3.4),Y(-1.02))
    s.l(X(.35),Y(-.02),X(.3),Y(-1.2),"#666",3); s.c(X(.72),Y(-.38),.11*k,"#f5e3cf"); s.p([(X(.72),Y(-.5)),(X(.8),Y(-.95)),(X(.35),Y(-.9)),(X(.05),Y(-1.1))],fecha=False,c="#a86",e=5)
    s.l(X(-1.5),Y(-1.735),X(3.9),Y(-1.735),"#8a6d3b",2); s.cota(X(-1.31),Y(-1.98),X(3.6),Y(-1.98),"4,90 m")
    cg=.27*d.C; s.c(X(cg),Y(-.62),6,"#d22","#d22"); s.t(X(cg)+10,Y(-.62)+5,"CG",12,"start",True,"#d22")
    # frontal
    y0=590; F=lambda y:500+y*k; s.t(30,535,"VISTA FRONTAL",13,"start",True)
    s.p([(F(-4),y0-14),(F(0),y0-8),(F(4),y0-14),(F(4),y0-3),(F(0),y0+6),(F(-4),y0-3)],"#dbe8f5")
    for g in (-1,1):
        s.l(F(g*2.2),y0,F(g*.33),y0+135,"#666",4); s.l(F(g*1.26),y0+68,F(g*1.26),y0,"#666",2); s.l(F(g*.3),y0+130,F(g*.85),y0+167,e=4); s.r(F(g*.85)-7,y0+145,14,46,"#eee",rx=5)
    s.r(F(-.33),y0+4,.66*k,1.2*k); s.r(F(-.2),y0+45,.4*k,.5*k,"#ddd"); s.c(F(0),y0+57,.8*k,c="#b98a4a",e=1.5)
    s.l(F(-4.2),y0+191,F(4.2),y0+191,"#8a6d3b"); s.cota(F(-4),y0+215,F(4),y0+215,"8,00 m")
    s.t(F(1.55),y0+82,"montante em V",12,"start"); s.t(F(2.35),y0+30,"contramontante (tubo vertical)",12,"start"); s.t(F(.85),y0+118,"hélice Ø 1,60 m",12,"start")
    # planta (metade)
    y1=850; s.t(30,835,"PLANTA (corda)",13,"start",True); s.r(230,y1,8*70,d.C*70,"#dbe8f5")
    for f in (.15,.65): s.l(230,y1+f*d.C*70,790,y1+f*d.C*70,"#666",1.5,"6 4")
    s.r(230,y1+.78*d.C*70,170,.22*d.C*70,"#c3d8ee",e=1); s.r(620,y1+.78*d.C*70,170,.22*d.C*70,"#c3d8ee",e=1)
    s.t(510,y1+35,"2 longarinas (tracejado), ailerons nas pontas",12); s.cota(815,y1,815,y1+d.C*70,"1,397 m"); s.t(510,y1+122,"Área 11,18 m²   |   Peso máximo 261 kg   |   Asa alta com montantes   |   Trem convencional",13,b=True); s.salva("01-tres-vistas")
def propulsao():
    s=Svg(1000,700,"2. Motor de moto girado 90°: a tampa do pinhão fica virada para a frente",ESQ)
    s.t(30,65,"VISTA DE CIMA",13,"start",True); s.seta(120,190,50,190,e=3); s.t(85,178,"frente",12,cor="#1560a8")
    s.r(330,110,170,160,"#e3e3e3",rx=8); s.t(415,185,"MOTOR",15,b=True); s.t(415,205,"virabrequim no",11); s.t(415,220,"sentido do voo",11)
    s.l(290,190,560,190,"#d22",1.5,"8 5"); s.r(302,215,28,22,"#999"); s.t(290,300,"eixo de saída do câmbio",12,"end"); s.l(285,290,312,238,"#555",1)
    s.r(296,140,12,115,"#c9a227","#555",1); s.t(296,128,"corrente 520",12); s.p([(195,160),(560,160)],fecha=False,c="#fff",e=0)
    s.r(380,45,50,65,"#ccc"); s.t(440,75,"escape: lado direito",12,"start",cor="#555"); s.r(385,270,40,45,"#ccc"); s.t(440,322,"carburador + aquecimento: lado esquerdo",12,"start",cor="#555")
    # nota: vista de cima com frente p/ esquerda => direita do aviao em cima
    s.r(500,120,14,140,"#b5b5b5"); s.t(530,115,"berço em tubo com 4 coxins",12,"start"); s.p([(514,130),(660,160),(660,230),(514,250)],fecha=True,e=3)
    s.r(660,140,10,110,"#888"); s.t(680,200,"parede de fogo",12,"start"); s.t(680,217,"(aço galvanizado 0,5 mm)",11,"start")
    s.t(30,365,"VISTA LATERAL",13,"start",True); s.r(330,440,170,170,"#e3e3e3",rx=8); s.r(360,395,110,45,"#ccc"); 
    for i in range(5): s.l(355,400+i*9,475,400+i*9,"#888",1.5)
    s.t(415,520,"cárter e câmbio",12); s.r(300,530,30,20,"#999"); s.t(314,575,"pinhão",11); s.r(296,440,12,108,"#c9a227","#555",1)
    s.r(190,431,150,18,"#777"); s.r(222,415,24,50,"#4a7ab5"); s.r(262,415,24,50,"#4a7ab5"); s.r(294,412,16,56,"#c9a227")
    s.r(160,410,30,60,"#ddd"); s.p([(160,240+150),(170,440),(160,640),(150,440)],"#b98a4a"); s.t(120,660,"hélice Ø 1,60 m",12)
    s.t(180,395,"cubo",11,"start"); s.t(232,494,"mancais 6206",11); s.p([(222,465),(222,476),(286,476),(286,465)],fecha=False,e=2)
    s.p([(500,425),(660,410),(660,600),(500,590)],e=3); s.l(500,425,660,600); s.l(500,590,660,410); s.r(660,400,10,215,"#888")
    for i,q in enumerate(["1. Motor inteiro, câmbio travado","    em uma marcha = 1ª redução","2. Corrente 520 = ajuste fino","3. Eixo separado recebe tração","    e empuxo; o câmbio não","    carrega a hélice","4. Giro horário visto do assento"]): s.t(695,430+i*24,q,12.5,"start")
    s.salva("02-motor-e-reducao")
def eixo():
    s=Svg(1000,520,"3. Eixo da hélice (corte)",ESQ+" Tolerâncias de rolamento conforme catálogo."); y=250
    s.l(60,y,930,y,"#d22",1,"14 5 3 5"); s.r(180,y-30,560,60,"#d0d0d0"); s.r(140,y-90,40,180,"#a9a9a9"); s.r(60,y-60,80,120,"#d9b27c"); s.r(40,y-75,20,150,"#aaa")
    for g in (-1,1): s.l(30,y+g*48,195,y+g*48,"#333",6)
    for x in (270,480):
        for g in (-1,1): s.r(x,y+(30 if g>0 else -72),50,42,"#4a7ab5"); s.r(x-8,y+(72 if g>0 else -90),66,18,"#777"); s.c(x+25,y+g*51,13,"#fff")
    s.r(262,y-104,274,14,"#777"); s.r(262,y+90,274,14,"#777")
    for g in (-1,1): s.r(600,y+(30 if g>0 else -110),26,80,"#c9a227"); s.r(626,y+(30 if g>0 else -50),40,20,"#c9a227")
    s.r(740,y-22,50,44,"#bbb"); s.r(700,y-46,40,92,"#999")
    for x,ty,t in ((100,390,"hélice de madeira"),(50,128,"placa frontal 6 mm"),(200,440,"flange 10 mm, 6 parafusos M8 8.8"),(295,120,"rolamento 6206-2RS (empuxo)"),(540,440,"rolamento 6206-2RS (flutuante)"),(630,120,"coroa da corrente, com chaveta"),(780,390,"porca M24 + contrapino")): s.t(x+(40 if x==50 else 0),ty,t,12)
    s.l(100,378,100,312,"#777",1); s.l(190,426,165,342,"#777",1); s.l(295,126,295,176,"#777",1); s.l(515,426,508,345,"#777",1); s.l(630,126,614,140,"#777",1); s.l(770,378,725,298,"#777",1)
    s.cota(295,383,505,383,"mín. 120 mm entre rolamentos"); s.t(460,y+5,"eixo Ø 30 mm, SAE 4140 novo, uma só peça com o flange",12); s.t(870,y-40,"traseira",12); s.salva("03-eixo-da-helice")
def caixa(s,x,y,w,h,t,f="#eef3f9"):
    s.r(x,y,w,h,f,rx=6); L=t.split("|"); [s.t(x+w/2,y+h/2+5+(i-(len(L)-1)/2)*16,q,12) for i,q in enumerate(L)]
def eletrico():
    s=Svg(1000,560,"4. Diagrama elétrico mínimo (12 V)","Adaptar ao chicote do motor comprado. Nenhum intertravamento da moto pode cortar a ignição em voo.")
    caixa(s,40,90,130,60,"BATERIA|12 V selada"); caixa(s,240,90,120,60,"FUSÍVEL|principal 20 A"); caixa(s,430,90,140,60,"CHAVE GERAL|(master)"); 
    s.l(170,120,240,120,"#c22",3); s.l(360,120,430,120,"#c22",3); s.l(570,120,900,120,"#c22",3); s.t(740,110,"barramento +12 V",12)
    for x,f,t in ((590,"5 A","INSTRUMENTOS|conta-giros, CHT"),(780,"15 A","RELÉ DE PARTIDA|(bobina e botão)")): s.l(x+60,120,x+60,180,"#c22",3); s.r(x+35,150,50,22,"#fff"); s.t(x+60,166,f,11); caixa(s,x-20,190,170,60,t)
    caixa(s,40,220,150,60,"ESTATOR|do motor"); caixa(s,240,220,150,60,"REGULADOR|RETIFICADOR"); s.l(190,250,240,250,"#b80",3); s.l(315,220,315,185,"#c22",3); s.l(315,185,400,185,"#c22",3); s.l(400,185,400,120,"#c22",3)
    caixa(s,40,370,150,60,"CDI original|da moto"); caixa(s,240,370,150,60,"BOBINA|e vela nova"); s.l(190,400,240,400,"#b80",3); caixa(s,440,340,210,50,"CHAVE DE CORTE 1|painel"); caixa(s,440,410,210,50,"CHAVE DE CORTE 2|junto à manete")
    s.l(115,430,115,490,"#333",3); s.l(115,490,700,490,"#333",3); s.l(650,365,700,365,"#333",3); s.l(650,435,700,435,"#333",3); s.l(700,365,700,490,"#333",3); s.t(720,430,"massa: fio de corte conforme o CDI",12,"start")
    s.t(545,325,"qualquer uma das duas para o motor",12); s.t(720,340,"RETIRAR: sensor de cavalete lateral,",12,"start",cor="#a33"); s.t(720,358,"de embreagem e de ponto morto",12,"start",cor="#a33"); s.l(115,370,115,320,"#c22",3); s.l(115,320,410,320,"#c22",3); s.l(410,320,410,170,"#c22",3); s.l(410,170,585,170,"#c22",3); s.l(585,170,585,120,"#c22",3); s.r(470,159,50,22,"#fff"); s.t(495,175,"10 A",11); s.t(40,75,"Motor de arranque: cabo grosso direto da bateria ao relé, sem passar pelos fusíveis abaixo.",12,"start"); s.salva("04-eletrico")
def combustivel():
    s=Svg(1000,480,"5. Sistema de combustível por gravidade","Fundo do tanque no mínimo 25 cm acima da cuba do carburador com o nariz 15° para cima. Conferir por ensaio de vazão.")
    caixa(s,60,80,240,110,"TANQUE PLÁSTICO|até 19 L, com respiro|e tela no bocal"); s.l(180,190,180,250,"#b80",5); caixa(s,90,250,180,46,"TORNEIRA de corte|ao alcance do piloto"); s.l(270,273,340,273,"#b80",5); caixa(s,340,245,130,56,"FILTRO|transparente"); s.l(470,273,540,273,"#b80",5); caixa(s,540,245,120,56,"parede de fogo|(passa-chapa)"); s.l(660,273,730,273,"#b80",5); caixa(s,730,245,180,56,"CARBURADOR|sem bomba")
    s.l(405,301,405,350,"#b80",5); caixa(s,320,350,170,46,"DRENO no ponto|mais baixo"); caixa(s,730,120,180,60,"CAIXA DE AR QUENTE|abraça o escape"); s.seta(820,180,820,243,"#c22",3); s.t(700,335,"mangueira nova 5/16\" (SAE 30R7 ou melhor),",12,"start"); s.t(700,353,"abraçadeiras novas, protegida do escape",12,"start"); s.seta(370,100,305,100); s.t(378,105,"respiro para fora, longe do escape",12,"start"); s.salva("05-combustivel")
def vn():
    s=Svg(1000,560,"6. Envelope de voo (V-n) a 261 kg","Calculado com CLmax 1,45 e -0,9. A VNE é a publicada para o Legal Eagle original; vale o valor dos planos, se menor."); X=lambda v:90+v*6; Y=lambda n:320-n*52
    for n in range(-3,6): s.l(90,Y(n),900,Y(n),"#ddd" if n else "#222",1); s.t(78,Y(n)+4,f"{n:+d}" if n else "0",12,"end")
    for v in range(0,140,20): s.l(X(v),Y(-3),X(v),Y(5),"#eee",1); s.t(X(v),Y(-3)+20,str(v),12)
    s.t(495,Y(-3)+42,"velocidade (km/h)",13); s.t(90,62,"fator de carga n",13,"start"); v1=d.vs(d.MTOW*9.81)*3.6; v2=v1*sqrt(1.45/.9)
    pos=[(X(v),Y((v/v1)**2)) for v in range(0,int(2*v1)+1,2)]+[(X(2*v1),Y(4)),(X(129),Y(4)),(X(129),Y(-2))]; neg=[(X(v),Y(-(v/v2)**2)) for v in range(int(v2*sqrt(2)),-1,-2)]
    s.p(pos+[(X(v2*sqrt(2)),Y(-2))]+neg,"#dbe8f5","#1560a8",3)
    a=2*pi*d.AR/(d.AR+2); WS=d.MTOW*9.81/d.S; mu=2*WS/(1.225*d.C*a*9.81); kg=.88*mu/(5.3+mu); D=kg*1.225*7.5*(129/3.6)*a/(2*WS)
    for g in (1,-1): s.l(X(0),Y(1),X(129),Y(1+g*D),"#c60",2,"7 5")
    s.t(X(40),Y(1.85),"rajada de 7,5 m/s",12,cor="#c60"); s.l(X(v1),Y(0),X(v1),Y(1),"#d22",2); s.t(X(v1),Y(0)+18,f"estol {v1:.0f}",12,cor="#d22"); s.t(X(116),Y(4)-10,"VA 116",12); s.t(X(129)+8,Y(1),"VNE 129",12,"start"); s.t(X(84),Y(3.1),"limite +4 g",13,cor="#1560a8",a="end"); s.t(X(110),Y(-2)+18,"limite -2 g",13,cor="#1560a8"); s.salva("06-envelope-vn")
def ensaio():
    s=Svg(1000,635,"7. Ensaio estático da asa: carga por faixa de 0,50 m (um painel)","Asa montada de cabeça para baixo, com os montantes reais. Ninguém embaixo da asa em nenhum momento."); m,mw=d.MTOW,28; f=[.5*(1+4/pi*sqrt(1-((i+.5)/8)**2)) for i in range(8)]; k=sum(f)
    for n,x0,cor in ((4,0,"#4a7ab5"),(6,40,"#c9772b")):
        p=(n*(m-mw)-mw)/2
        for i,q in enumerate(f): h=p*q/k*2.2; x=130+i*100+x0; s.r(x,330-h,36,h,cor,"none"); s.t(x+18,324-h,f"{p*q/k:.0f}",12)
    s.l(110,330,940,330); [s.t(168+i*100,350,f"{i*.5:.1f}-{(i+1)*.5:.1f} m",11) for i in range(8)]
    s.r(300,58,16,16,"#4a7ab5","none"); s.t(322,71,"4 g limite: total 452 kg por painel",13,"start"); s.r(620,58,16,16,"#c9772b","none"); s.t(642,71,"6 g último: 684 kg",13,"start")
    s.l(60,590,950,590,"#8a6d3b"); s.r(80,390,50,200,"#ccc"); s.p([(130,520),(930,526),(930,540),(130,534)],"#dbe8f5")
    for i in range(16): s.r(140+i*49,500+i*.35,40,20,"#d9c39a",rx=5)
    s.l(130,402,570,522,"#444",5); s.c(130,402,6,"#d22"); s.c(570,522,6,"#d22")
    s.t(145,392,"fixação inferior da fuselagem (fica em cima, pois tudo está invertido)",12,"start"); s.t(400,450,"montante real ACIMA da asa, em tração como no voo +g",12,"start",True)
    s.t(500,560,"sacos centrados a 25-30% da corda, da raiz para a ponta, alternando os lados",12); s.t(950,485,"medir flecha na ponta",12,"end"); s.t(105,378,"cavalete",12); s.salva("07-ensaio-da-asa")
def bancada():
    s=Svg(1000,470,"8. Ensaio do motor e da tração estática","Área isolada: ninguém no plano da hélice nem a menos de 15 m dela. Corte de ignição na mão do operador.")
    s.l(40,390,960,390,"#8a6d3b",3); s.r(330,310,260,24,"#aaa"); [s.c(x,352,20,"#eee") for x in (370,550)]; [s.l(x,334,x,352) for x in (370,550)]; s.r(400,200,130,110,"#e3e3e3",rx=6); s.t(465,260,"motor completo",12); s.r(350,215,50,16,"#777"); s.p([(345,80),(353,223),(345,366),(337,223)],"#b98a4a"); s.seta(330,223,230,223,"#c22",4); s.t(260,210,"tração",13,cor="#c22")
    s.l(590,322,690,322,"#333",3); s.r(690,300,90,44,"#cfe3cf"); s.t(735,327,"balança",12); s.l(780,322,870,322,"#333",3); s.r(870,240,26,150,"#999"); s.t(883,228,"poste ou trator",12); s.t(500,415,"carrinho livre, piso nivelado, corrente de segurança frouxa em paralelo com a balança",12)
    s.t(560,110,"meta: 101 kgf   |   mínimo aceitável: 91 kgf",15,"start",True); s.t(560,135,"motor quente, rotação máxima, vento calmo",12,"start"); s.salva("08-bancada")
for f in (vistas,propulsao,eixo,eletrico,combustivel,vn,ensaio,bancada): f()
