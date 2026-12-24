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
    s=Svg(1000,1010,"Três vistas: Double Eagle com motor VW 1835",ESQ); k=110; ox=230
    X=lambda x:ox+x*k*1.118; Y=lambda z:270-z*k      # z=0 na asa
    s.t(30,62,"VISTA LATERAL",13,"start",True)
    s.p([(X(0),Y(.04)),(X(.1),Y(.13)),(X(.45),Y(.17)),(X(1.0),Y(.10)),(X(1.397),Y(0)),(X(0),Y(-.02))],"#dbe8f5")
    up=[(-.55,-.45),(.05,-.05),(1.2,-.08),(3.45,-.62)]; lo=[(-.55,-.95),(.25,-1.2),(1.2,-1.12),(3.45,-.78)]
    for q in (up,lo): s.p([(X(a),Y(b)) for a,b in q],fecha=False,e=3)
    for a,b in ((up[0],lo[0]),(up[1],lo[1]),(up[1],lo[0]),(up[2],lo[2]),(up[2],lo[1]),(up[3],lo[3])): s.l(X(a[0]),Y(a[1]),X(b[0]),Y(b[1]))
    for x1,z1,x2,z2 in ((1.75,-.21,1.75,-1.035),(2.3,-.344,2.3,-.952),(2.9,-.488,2.9,-.863),(1.2,-1.12,1.75,-.21),(1.75,-1.035,2.3,-.344),(2.3,-.952,2.9,-.488)): s.l(X(x1),Y(z1),X(x2),Y(z2),e=1.5)
    s.p([(X(2.95),Y(-.55)),(X(3.25),Y(.12)),(X(3.6),Y(.12)),(X(3.6),Y(-.72)),(X(3.45),Y(-.72))],"#dbe8f5"); s.l(X(3.3),Y(.12),X(3.3),Y(-.62),e=1)
    s.r(X(-1.13),Y(-.42),.42*k*1.118,.3*k,"#ddd"); s.t(X(-.92),Y(-.61),"VW",12); s.r(X(-1.25),Y(-.43),.1*k*1.118,.2*k,"#bbb")
    s.p([(X(-1.31),Y(.28)),(X(-1.27),Y(-.52)),(X(-1.31),Y(-1.32)),(X(-1.35),Y(-.52))],"#b98a4a")
    for a,b in ((-.55,-.45),(-.95,-.95),(-.55,-.95)): s.l(X(-.71),Y(a),X(-.55),Y(b),e=2)
    s.r(X(2.85),Y(-.6),.75*k,6,"#9fc0e0"); s.c(X(.18),Y(-1.52),.21*k,"#eee"); s.l(X(.15),Y(-1.2),X(.18),Y(-1.52),e=4); s.c(X(3.4),Y(-1.02),.07*k,"#eee"); s.l(X(3.3),Y(-.78),X(3.4),Y(-1.02))
    s.l(X(.35),Y(-.02),X(.3),Y(-1.2),"#666",3); s.c(X(.72),Y(-.38),.11*k,"#f5e3cf"); s.p([(X(.72),Y(-.5)),(X(.8),Y(-.95)),(X(.35),Y(-.9)),(X(.05),Y(-1.1))],fecha=False,c="#a86",e=5)
    s.l(X(-1.5),Y(-1.735),X(3.9),Y(-1.735),"#8a6d3b",2); s.cota(X(-1.31),Y(-1.98),X(3.6),Y(-1.98),"5,49 m")
    cg=.27*d.C; s.c(X(cg),Y(-.62),6,"#d22","#d22"); s.t(X(cg)+10,Y(-.62)+5,"CG",12,"start",True,"#d22")
    # frontal
    y0=590; F=lambda y:500+y*k; s.t(30,535,"VISTA FRONTAL",13,"start",True)
    s.p([(F(-4.3),y0-14),(F(0),y0-8),(F(4.3),y0-14),(F(4.3),y0-3),(F(0),y0+6),(F(-4.3),y0-3)],"#dbe8f5")
    for g in (-1,1):
        s.l(F(g*2.4),y0,F(g*.5),y0+135,"#666",4); s.l(F(g*1.45),y0+68,F(g*1.45),y0,"#666",2); s.l(F(g*.3),y0+130,F(g*.85),y0+167,e=4); s.r(F(g*.85)-7,y0+145,14,46,"#eee",rx=5)
    s.r(F(-.5),y0+4,1.0*k,1.2*k); s.r(F(-.38),y0+40,.76*k,.3*k,"#ddd"); s.c(F(0),y0+57,.785*k,c="#b98a4a",e=1.5)
    s.l(F(-4.2),y0+191,F(4.2),y0+191,"#8a6d3b"); s.cota(F(-4.3),y0+215,F(4.3),y0+215,"8,61 m")
    s.t(F(1.75),y0+82,"montante em V",12,"start"); s.t(F(2.55),y0+30,"contramontante (tubo vertical)",12,"start"); s.t(F(1.05),y0+118,"hélice Ø 1,57 m",12,"start")
    # planta (metade)
    y1=850; s.t(30,835,"PLANTA (corda)",13,"start",True); s.r(209,y1,8.61*70,d.C*70,"#dbe8f5")
    for f in (.15,.65): s.l(209,y1+f*d.C*70,812,y1+f*d.C*70,"#666",1.5,"6 4")
    s.r(209,y1+.78*d.C*70,170,.22*d.C*70,"#c3d8ee",e=1); s.r(642,y1+.78*d.C*70,170,.22*d.C*70,"#c3d8ee",e=1)
    s.t(510,y1+35,"2 longarinas (tracejado), ailerons nas pontas",12); s.cota(832,y1,832,y1+d.C*70,"1,397 m"); s.t(510,y1+122,"Área 11,8 m²   |   Projeto 408 kg, adotado 330 kg   |   Asa alta com montantes   |   Trem convencional",13,b=True); s.salva("tres-vistas")
def propulsao():
    s=Svg(1000,640,"Motor VW 1835 em tração direta (sem redução)",ESQ)
    s.t(30,65,"VISTA DE CIMA",13,"start",True); s.seta(120,200,50,200,e=3); s.t(85,188,"frente",12,cor="#1560a8")
    s.p([(205,70),(212,200),(205,330),(198,200)],"#b98a4a"); s.r(212,165,16,70,"#999"); s.r(228,185,42,30,"#777"); s.r(270,150,230,100,"#e3e3e3",rx=6); s.t(385,205,"cárter VW",13,b=True)
    for y in (95,250):
        for x in (285,395):
            s.r(x,y,90,55,"#ccc"); [s.l(x+8+i*12,y+4,x+8+i*12,y+51,"#888",1.5) for i in range(7)]
    for y in (80,320): s.p([(255,y-14 if y<200 else y+14),(275,y),(500,y),(500,y+(15 if y<200 else -15)),(275,y+(15 if y<200 else -15))],"#dbe8f5","#1560a8",1.5)
    s.seta(240,85,272,85); s.seta(240,320,272,320); s.t(385,62,"captador de ar sobre os cilindros",12); s.t(385,352,"captador também leva ar aos cilindros de trás",12)
    s.r(500,130,14,140,"#b5b5b5"); s.p([(514,140),(650,160),(650,240),(514,260)],e=3); s.r(650,140,10,120,"#888"); s.t(670,195,"parede de fogo",12,"start"); s.t(560,125,"berço dos planos",12)
    s.t(30,400,"VISTA LATERAL",13,"start",True); s.p([(205,390),(212,500),(205,610),(198,500)],"#b98a4a"); s.r(212,470,16,60,"#999"); s.r(228,487,42,26,"#777"); s.r(270,450,230,110,"#e3e3e3",rx=6); s.t(385,540,"cárter e óleo",12)
    for x in (320,430): s.c(x,495,30,"#ccc")
    s.p([(514,455),(650,440),(650,570),(514,550)],e=3); s.r(650,430,10,150,"#888"); s.r(345,560,80,40,"#ccc"); s.t(440,590,"carburador e ar quente",12,"start"); s.t(130,595,"hélice Ø 1,57 m",12)
    for i,q in enumerate(["1. Hélice direto no virabrequim","2. Cubo e cárter conforme os planos","3. Cilindros de 92 mm (1835 cc)","4. Sem ventoinha nem capelas do Fusca","5. 3.400 rpm no máximo","6. Giro: conferir antes de comprar a hélice"]): s.t(680,440+i*26,q,12.5,"start")
    s.salva("motor")
def comparacao():
    s=Svg(1000,470,"Subida a 900 m de altitude, 30 °C, piloto de 100 kg","Calculado. Barras do VW 1835: hipótese conservadora e otimista. O ensaio de tração decide qual vale."); r=d.rho(900,30)
    X=lambda v:400+v*180
    for v in (0,1,2,3): s.l(X(v),60,X(v),400,"#ddd",1); s.t(X(v),420,f"{v} m/s",12)
    for i,(n,vz,ar,al,P,Pc,eta,fm,D,mx) in enumerate(d.OPC):
        l=20 if "Double" in n else 10; m=vz+d.PILOTO+d.EQUIP+l*d.DENS; rc=d.subida(m,P,r,eta,ar,al)[0]; y=70+i*55; ok=rc>=1.2 and m<=mx
        s.r(X(0),y,rc*180,32,"#3d8f5f" if ok else "#c0563f","none"); s.t(390,y+21,n,12.5,"end"); s.t(X(rc)+8,y+21,f"{rc:.1f}"+(" (acima do peso máximo)" if m>mx else ""),13,"start",True)
    s.l(X(1.2),60,X(1.2),400,"#222",2,"6 4"); s.t(X(1.2)+6,398,"mínimo do projeto: 1,2 m/s",12,"start"); s.salva("comparacao-de-motores")
def caixa(s,x,y,w,h,t,f="#eef3f9"):
    s.r(x,y,w,h,f,rx=6); L=t.split("|"); [s.t(x+w/2,y+h/2+5+(i-(len(L)-1)/2)*16,q,12) for i,q in enumerate(L)]
def eletrico():
    s=Svg(1000,560,"Diagrama elétrico mínimo (12 V)","Seguir os planos do motor. Desligar a chave geral pode parar o motor se a ignição depender da bateria.")
    caixa(s,40,90,130,60,"BATERIA|12 V selada"); caixa(s,240,90,120,60,"FUSÍVEL|principal 20 A"); caixa(s,430,90,140,60,"CHAVE GERAL|(master)"); 
    s.l(170,120,240,120,"#c22",3); s.l(360,120,430,120,"#c22",3); s.l(570,120,900,120,"#c22",3); s.t(740,110,"barramento +12 V",12)
    for x,f,t in ((590,"5 A","INSTRUMENTOS|conta-giros, CHT"),(780,"15 A","RELÉ DE PARTIDA|(bobina e botão)")): s.l(x+60,120,x+60,180,"#c22",3); s.r(x+35,150,50,22,"#fff"); s.t(x+60,166,f,11); caixa(s,x-20,190,170,60,t)
    caixa(s,40,220,150,60,"ALTERNADOR|dos planos"); caixa(s,240,220,150,60,"REGULADOR|RETIFICADOR"); s.l(190,250,240,250,"#b80",3); s.l(315,220,315,185,"#c22",3); s.l(315,185,400,185,"#c22",3); s.l(400,185,400,120,"#c22",3)
    caixa(s,40,370,150,60,"IGNIÇÃO|conforme os planos"); caixa(s,240,370,150,60,"VELAS|novas"); s.l(190,400,240,400,"#b80",3); caixa(s,440,340,210,50,"CHAVE DE CORTE 1|painel"); caixa(s,440,410,210,50,"CHAVE DE CORTE 2|junto à manete")
    s.l(115,430,115,490,"#333",3); s.l(115,490,700,490,"#333",3); s.l(650,365,700,365,"#333",3); s.l(650,435,700,435,"#333",3); s.l(700,365,700,490,"#333",3); s.t(720,430,"massa: corte conforme a ignição usada",12,"start")
    s.t(545,325,"qualquer uma das duas para o motor",12);  s.l(115,370,115,320,"#c22",3); s.l(115,320,410,320,"#c22",3); s.l(410,320,410,170,"#c22",3); s.l(410,170,585,170,"#c22",3); s.l(585,170,585,120,"#c22",3); s.r(470,159,50,22,"#fff"); s.t(495,175,"10 A",11); s.t(40,75,"Motor de arranque: cabo grosso direto da bateria ao relé, sem passar pelos fusíveis abaixo.",12,"start"); s.salva("eletrica")
def combustivel():
    s=Svg(1000,480,"Sistema de combustível por gravidade","Fundo do tanque no mínimo 25 cm acima da cuba do carburador com o nariz 15° para cima. Vazão mínima no ensaio: 33 L/h.")
    caixa(s,60,80,240,110,"TANQUE|até 38 L, com respiro|e tela no bocal"); s.l(180,190,180,250,"#b80",5); caixa(s,90,250,180,46,"TORNEIRA de corte|ao alcance do piloto"); s.l(270,273,340,273,"#b80",5); caixa(s,340,245,130,56,"FILTRO|transparente"); s.l(470,273,540,273,"#b80",5); caixa(s,540,245,120,56,"parede de fogo|(passa-chapa)"); s.l(660,273,730,273,"#b80",5); caixa(s,730,245,180,56,"CARBURADOR|sem bomba")
    s.l(405,301,405,350,"#b80",5); caixa(s,320,350,170,46,"DRENO no ponto|mais baixo"); caixa(s,730,120,180,60,"CAIXA DE AR QUENTE|abraça o escape"); s.seta(820,180,820,243,"#c22",3); s.t(700,335,"mangueira nova 5/16\" (SAE 30R7 ou melhor),",12,"start"); s.t(700,353,"abraçadeiras novas, protegida do escape",12,"start"); s.seta(370,100,305,100); s.t(378,105,"respiro para fora, longe do escape",12,"start"); s.salva("combustivel")
def vn():
    s=Svg(1000,560,"Envelope de voo (V-n) a 330 kg","Calculado com CLmax 1,45 e -0,9. A VNE de 129 km/h é provisória: vale a dos planos, se menor."); X=lambda v:90+v*6; Y=lambda n:320-n*52
    for n in range(-3,6): s.l(90,Y(n),900,Y(n),"#ddd" if n else "#222",1); s.t(78,Y(n)+4,f"{n:+d}" if n else "0",12,"end")
    for v in range(0,140,20): s.l(X(v),Y(-3),X(v),Y(5),"#eee",1); s.t(X(v),Y(-3)+20,str(v),12)
    s.t(495,Y(-3)+42,"velocidade (km/h)",13); s.t(90,62,"fator de carga n",13,"start"); v1=d.vs(d.MOP*9.81)*3.6; v2=v1*sqrt(1.45/.9)
    pos=[(X(v),Y((v/v1)**2)) for v in range(0,int(2*v1)+1,2)]+[(X(2*v1),Y(4)),(X(129),Y(4)),(X(129),Y(-2))]; neg=[(X(v),Y(-(v/v2)**2)) for v in range(int(v2*sqrt(2)),-1,-2)]
    s.p(pos+[(X(v2*sqrt(2)),Y(-2))]+neg,"#dbe8f5","#1560a8",3)
    a=2*pi*d.AR/(d.AR+2); WS=d.MOP*9.81/d.S; mu=2*WS/(1.225*d.C*a*9.81); kg=.88*mu/(5.3+mu); D=kg*1.225*7.5*(129/3.6)*a/(2*WS)
    for g in (1,-1): s.l(X(0),Y(1),X(129),Y(1+g*D),"#c60",2,"7 5")
    s.t(X(40),Y(1.85),"rajada de 7,5 m/s",12,cor="#c60"); s.l(X(v1),Y(0),X(v1),Y(1),"#d22",2); s.t(X(v1),Y(0)+18,f"estol {v1:.0f}",12,cor="#d22"); s.t(X(2*v1)-4,Y(4)-10,f"VA {2*v1:.0f}",12,"end"); s.t(X(129)+8,Y(1),"VNE 129",12,"start"); s.t(X(84),Y(3.1),"limite +4 g",13,cor="#1560a8",a="end"); s.t(X(110),Y(-2)+18,"limite -2 g",13,cor="#1560a8"); s.salva("envelope-de-voo")
def ensaio():
    s=Svg(1000,635,"Ensaio estático da asa: carga por faixa de 0,54 m (um painel)","Asa montada de cabeça para baixo, com os montantes reais. Ninguém embaixo da asa em nenhum momento."); mw=31; f=[.5*(1+4/pi*sqrt(1-((i+.5)/8)**2)) for i in range(8)]; k=sum(f)
    for m,x0,cor in ((d.MOP,0,"#4a7ab5"),(d.MPROJ,40,"#c9772b")):
        p=(4*(m-mw)-mw)/2
        for i,q in enumerate(f): h=p*q/k*2.0; x=130+i*100+x0; s.r(x,330-h,36,h,cor,"none"); s.t(x+18,324-h,f"{p*q/k:.0f}",12)
    s.l(110,330,940,330); [s.t(168+i*100,350,f"{i*.54:.1f}-{(i+1)*.54:.1f} m",11) for i in range(8)]
    s.r(300,58,16,16,"#4a7ab5","none"); s.t(322,71,"4 g a 330 kg: 582 kg por painel",13,"start"); s.r(620,58,16,16,"#c9772b","none"); s.t(642,71,"4 g a 408 kg: 739 kg por painel",13,"start")
    s.l(60,590,950,590,"#8a6d3b"); s.r(80,390,50,200,"#ccc"); s.p([(130,520),(930,526),(930,540),(130,534)],"#dbe8f5")
    for i in range(16): s.r(140+i*49,500+i*.35,40,20,"#d9c39a",rx=5)
    s.l(130,402,570,522,"#444",5); s.c(130,402,6,"#d22"); s.c(570,522,6,"#d22")
    s.t(145,392,"fixação inferior da fuselagem (fica em cima, pois tudo está invertido)",12,"start"); s.t(400,450,"montante real ACIMA da asa, em tração como no voo +g",12,"start",True)
    s.t(500,560,"sacos centrados a 25-30% da corda, da raiz para a ponta, alternando os lados",12); s.t(950,485,"medir flecha na ponta",12,"end"); s.t(105,378,"cavalete",12); s.salva("ensaio-da-asa")
def bancada():
    s=Svg(1000,470,"Ensaio do motor e da tração estática","Área isolada: ninguém no plano da hélice nem a menos de 15 m dela. Corte de ignição na mão do operador.")
    s.l(40,390,960,390,"#8a6d3b",3); s.r(330,310,260,24,"#aaa"); [s.c(x,352,20,"#eee") for x in (370,550)]; [s.l(x,334,x,352) for x in (370,550)]; s.r(400,200,130,110,"#e3e3e3",rx=6); s.t(465,260,"motor completo",12); s.r(350,215,50,16,"#777"); s.p([(345,80),(353,223),(345,366),(337,223)],"#b98a4a"); s.seta(330,223,230,223,"#c22",4); s.t(260,210,"tração",13,cor="#c22")
    s.l(590,322,690,322,"#333",3); s.r(690,300,90,44,"#cfe3cf"); s.t(735,327,"balança",12); s.l(780,322,870,322,"#333",3); s.r(870,240,26,150,"#999"); s.t(883,228,"poste ou trator",12); s.t(500,415,"carrinho livre, piso nivelado, corrente de segurança frouxa em paralelo com a balança",12)
    s.t(560,110,"a 900 m e 20 °C: mínimo de 98 kgf",15,"start",True); s.t(560,135,"ao nível do mar, 15 °C: mínimo de 112 kgf",12,"start"); s.salva("ensaio-de-tracao")
AZ,VD,VM,CZ="#1560a8","#2f7d4f","#b8402a","#888"
def rot(s,x1,y1,x2,y2,t,a="start"):
    s.l(x1,y1,x2,y2,CZ,1); s.c(x2,y2,3,"#222"); s.t(x1+(-5 if a=="end" else 5 if a=="start" else 0),y1+(4 if a!="middle" else -6),t,13,a)
def ok(s,x,y,t): s.t(x,y,"CERTO: "+t,13,"middle",True,VD)
def nao(s,x,y,t): s.t(x,y,"ERRADO: "+t,13,"middle",True,VM)
def partes():
    s=Svg(1000,560,"Nomes das partes","Desenho didático, fora de escala."); az="#dbe8f5"
    s.p([(330,150),(345,132),(400,125),(520,140),(590,152),(330,156)],az)
    s.p([(230,215),(340,160),(560,165),(880,235)],fecha=False,e=4); s.p([(230,290),(370,330),(560,320),(880,262)],fecha=False,e=4)
    for a,b,c,e in ((230,215,230,290),(340,160,370,330),(560,165,560,320),(660,187,660,302),(770,211,770,282),(880,235,880,262),(230,290,340,160),(560,320,660,187),(660,302,770,211)): s.l(a,b,c,e)
    s.p([(790,215),(840,120),(905,120),(905,262),(880,262)],az); s.l(860,120,860,240); s.r(770,225,135,9,"#9fc0e0"); s.l(850,225,850,234)
    s.r(130,212,90,55,"#ddd"); s.t(175,245,"motor",13); s.r(112,225,18,24,"#999"); s.p([(100,120),(110,237),(100,354),(92,237)],"#b98a4a")
    s.l(400,155,368,328,"#666",5); s.c(360,390,38,"#eee"); s.l(355,328,360,390,e=5); s.c(895,300,12,"#eee"); s.l(880,262,895,300)
    s.c(480,215,20,"#f5e3cf"); s.p([(480,236),(490,295),(420,288),(375,318)],fecha=False,c="#a86",e=7); s.l(415,250,405,318,"#222",4)
    s.r(215,205,8,95,"#777")
    for q in ((60,90,98,150,"hélice","middle"),(230,95,219,206,"parede de fogo","middle"),(430,85,450,128,"asa","middle"),(560,70,500,138,"longarinas (dentro da asa)","start"),(640,115,680,192,"longarão (tubo)","middle"),(840,80,845,120,"deriva (parte fixa)","middle"),(935,175,890,175,"leme","start"),(700,400,800,232,"estabilizador horizontal","end"),(720,440,880,232,"profundor (parte móvel)","end"),(910,350,897,312,"bequilha","middle"),(250,400,322,390,"roda do trem principal","end"),(250,440,384,240,"montante (sustenta a asa)","end"),(470,400,408,290,"manche","start"),(150,330,180,268,"berço prende o motor aqui atrás","middle")): rot(s,*q)
    s.l(60,430,20,430,CZ,1) if 0 else None; s.salva("partes-do-aviao")
def asa():
    s=Svg(1000,520,"Asa por dentro (um painel, visto de cima)","Quantidade de nervuras e posições reais: as dos planos."); s.r(80,120,840,250,"#eef4fa")
    s.p([(80,120),(920,120),(920,135),(80,135)],"#c9dbee"); s.r(80,165,840,14,"#c9a26b"); s.r(80,290,840,12,"#c9a26b")
    for i in range(12): s.r(80+i*75,120,6,250,"#a57c45","#7a5a2c",1)
    for i in range(0,11,2): s.l(86+i*75,290,80+(i+2)*75 if i<10 else 905,179,"#b8402a",2); s.l(86+i*75,179,80+(i+2)*75 if i<10 else 905,290,"#b8402a",2)
    s.r(600,310,315,58,"#9fc0e0"); s.c(545,172,8,"#d22"); s.c(545,296,8,"#d22"); s.c(80,172,8,"#d22"); s.c(80,296,8,"#d22")
    for q in ((170,75,170,125,"bordo de ataque (frente)","middle"),(420,75,420,170,"longarina dianteira: a peça mais importante","middle"),(700,75,694,150,"nervuras: dão a forma","middle"),(150,430,150,298,"longarina traseira","middle"),(420,430,400,245,"diagonais: impedem a asa de dobrar para trás","middle"),(760,430,760,345,"aileron (parte móvel)","middle")): s.l(q[0],q[1],q[2],q[3],CZ,1); s.c(q[2],q[3],3,"#222"); s.t(q[0],q[1]+(-6 if q[1]<120 else 16),q[4],13)
    s.t(38,235,"lado da",12); s.t(38,250,"fuselagem",12); s.t(965,245,"ponta",12); s.c(300,478,6,"#d22"); s.t(315,483,"ferragens: ligação com a fuselagem e com os montantes",13,"start"); s.salva("asa-por-dentro")
def longarina():
    s=Svg(1000,470,"Longarina: como é e o que pode dar errado","Espessuras e alturas: as dos planos."); md="#dcb47a"
    s.t(170,65,"CORTE",13,b=True)
    for y in (90,290): s.r(120,y,100,50,md); [s.l(125+i*14,y+4,131+i*14,y+46,"#a57c45",1) for i in range(7)]
    s.r(108,90,12,250,"#b98a4a"); s.t(235,120,"mesa superior: madeira maciça",13,"start"); s.t(235,320,"mesa inferior: madeira maciça",13,"start"); s.t(235,215,"alma: compensado de 1/8\"",13,"start"); s.l(232,210,120,210,CZ,1); s.t(170,375,"cola em toda a área de contato",13,cor=VM)
    s.t(760,65,"DIREÇÃO DO VEIO (vista de lado)",13,b=True)
    s.r(560,85,400,40,md); [s.l(562,92+i*8,958,91+i*8,"#8a6433",1) for i in range(5)]; ok(s,760,147,"veio paralelo à peça")
    s.r(560,170,400,40,md); [s.l(562+i*50,208,622+i*50 if i<7 else 958,172,"#8a6433",1) for i in range(8)]; nao(s,760,232,"veio atravessado: quebra na diagonal")
    s.r(560,255,400,40,md); s.c(740,275,13,"#6b4520"); nao(s,760,317,"nó")
    s.r(560,340,190,20,md); s.r(560,362,190,20,md); s.l(560,361,750,361,"#e08a00",4); [s.c(575+i*32,384,3,"#e08a00","#e08a00") for i in range(6)]; ok(s,655,410,"filete contínuo de cola")
    s.r(780,340,180,20,md); s.r(780,364,180,20,md); s.l(790,362,850,362,"#e08a00",3); nao(s,870,410,"falha na cola"); s.salva("longarina")
def solda():
    s=Svg(1000,520,"Solda de tubos: encaixe e aparência","A aprovação vem do corpo de prova cortado e dobrado, não só da aparência."); T="#c7ccd1"
    s.t(170,65,"1. ENCAIXE",13,b=True); s.t(660,65,"2. CORDÃO",13,b=True)
    for x,g in ((60,0),(60,18)):
        y=100 if not g else 290; s.r(x,y+90,230,40,T); s.p([(x+90,y),(x+140,y),(x+140,y+90-g)]+[(x+90+50*(1-i/10),y+90-g+(0 if not g else (8 if i%2 else 0))) for i in range(11)]+[(x+90,y)],T)
        (ok if not g else nao)(s,x+115,y+155,"boca de peixe, folga até 0,8 mm" if not g else "folga grande tapada com solda")
    def cord(y,h,n,c,t,b):
        s.r(400,y,520,56,T); s.l(400,y+28,920,y+28,"#666",1)
        for i in range(n): s.o.append(f'<ellipse cx="{430+i*460/(n-1):.0f}" cy="{y+28}" rx="{460/(n-1)*.8:.0f}" ry="{h(i):.0f}" fill="{c}" stroke="#555" stroke-width="1"/>')
        (ok if b else nao)(s,660,y+76,t)
    cord(85,lambda i:11,34,"#e3e6ea","escamas iguais, largura constante, sem mordedura",True)
    cord(185,lambda i:6+(i*7%13),20,"#9b8f86","irregular, com furos e respingos",False)
    s.r(400,285,520,56,T); s.r(420,309,480,8,"#eee","#555",1,4); nao(s,660,361,"cordão alto e fino: não penetrou (solda fria)")
    s.r(400,385,520,56,T); s.r(420,398,480,30,"#8c98a6","#444",1,10); s.l(420,396,900,396,VM,2); s.l(420,430,900,430,VM,2); nao(s,660,461,"largo e com sulco na borda: calor demais"); s.salva("solda")
def unioes():
    s=Svg(1000,760,"Parafusos e cabos: certo e errado","Fonte dos critérios: FAA AC 43.13-1B, capítulo 7."); P,B="#c7ccd1","#7d8791"
    def paraf(x,rosca,fio):
        s.r(x-60,120,120,30,P); s.r(x-60,150,120,30,P); s.r(x-22,96,44,16,B); s.r(x-26,112,52,8,"#aaa"); s.r(x-11,120,22,60+8+22+fio,B); s.r(x-26,180,52,8,"#aaa"); s.r(x-20,188,40,22,B)
        for i in range(int((188+22+fio-rosca)/5)): s.l(x-11,rosca+i*5,x+11,rosca+i*5,"#222",1)
    paraf(130,183,14); ok(s,130,250,"corpo liso na junta"); s.t(130,268,"e rosca saindo da porca",12)
    paraf(375,135,14); nao(s,375,250,"rosca na chapa"); s.t(375,268,"parafuso curto de corpo",12)
    paraf(630,183,-8); nao(s,630,250,"rosca não sai da porca"); s.t(630,268,"parafuso curto demais",12)
    s.p([(790,110),(970,110),(970,200),(790,200)],P); s.c(905,155,16,"#fff"); s.cota(905,186,970,186,"2 D"); s.c(812,155,16,"#fff"); s.t(880,232,"Furo a 2 diâmetros da borda",12,b=True); s.t(880,250,"direita: certo; esquerda: errado",12)
    s.t(150,315,"PORCA CASTELO",13,b=True); s.r(120,340,60,18,B); s.r(110,358,80,60,B); [s.r(118+i*27,418,12,18,"#fff") for i in range(3)]; s.r(138,418,24,42,B); s.l(108,428,192,428,VM,4); s.p([(192,428),(200,412)],fecha=False,c=VM,e=4); s.p([(192,428),(200,444)],fecha=False,c=VM,e=4); s.t(150,485,"contrapino novo, pontas abertas",12.5); s.t(150,503,"obrigatório em toda junta que gira",12.5,b=True)
    s.t(640,315,"OLHAL DE CABO COM LUVA DE COBRE",13,b=True); s.p([(400,385),(430,350),(490,362),(490,408),(430,420)],"#eee",B,8); s.t(445,390,"sapatilha",12); s.r(500,366,170,38,"#c98650"); s.l(495,376,860,376,"#555",5); s.l(495,394,690,394,"#555",5)
    for x,n in ((522,"2ª"),(578,"1ª"),(634,"3ª")): s.r(x,360,22,50,"#a8642f"); s.t(x+11,435,n,13,b=True)
    s.t(590,458,"ordem dos 3 apertos no cabo de 1/8\": centro, lado da sapatilha, ponta",12.5); s.t(780,425,"ponta do cabo sai da luva",12); s.l(720,418,692,398,CZ,1)
    s.t(500,560,"SENTIDO DOS COMANDOS: confira sempre com duas pessoas",14,b=True)
    for i,(a,b) in enumerate((("Manche para TRÁS","profundor SOBE"),("Manche para a FRENTE","profundor DESCE"),("Manche para a DIREITA","aileron direito SOBE, esquerdo DESCE"),("Pedal DIREITO","leme vai para a DIREITA"))):
        x=30+i%2*480; y=580+i//2*70; s.r(x,y,460,56,"#eef3f9",rx=6); s.t(x+12,y+34,a,13,"start",True); s.t(x+448,y+34,b,13,"end")
    s.salva("parafusos-cabos-comandos")
def pesagem():
    s=Svg(1000,470,"Pesagem e centro de gravidade: exemplo com números inventados","Os números são só para treinar a conta. Use as medidas do seu avião."); s.p([(300,150),(320,132),(470,140),(540,152),(300,156)],"#dbe8f5"); s.p([(190,190),(320,160),(520,165),(880,190),(880,215),(380,265),(200,250)],"#f3f5f7",e=3); s.r(120,190,70,50,"#ddd"); s.c(325,310,34,"#eee"); s.l(330,262,325,310,e=5); s.c(880,322,12,"#eee"); s.l(870,215,880,322); s.r(280,346,90,16,"#cfe3cf"); s.r(845,336,70,26,"#cfe3cf")
    s.l(300,90,300,430,VM,1.5,"6 4"); s.t(300,82,"referência: bordo de ataque da asa",12.5,cor=VM); s.cota(300,400,325,400,""); s.t(345,404,"0,08 m",12.5,"start",cor=AZ); s.cota(300,425,880,425,"4,20 m"); s.t(325,382,"91,5 kg em cada roda",12.5,"start"); s.t(880,382,"6 kg",12.5)
    s.t(560,300,"avião nivelado em atitude de voo,",12.5,"start"); s.t(560,318,"com a cauda apoiada na altura certa",12.5,"start"); s.salva("pesagem")
def pista():
    s=Svg(1000,430,"Pista: até que altura pode haver obstáculo","Calculado a 900 m, 30 °C, 309 kg, sem vento, com o obstáculo limitado à metade da altura do avião."); X=lambda m:60+m*.29; Y=lambda h:340-h*1.1
    s.l(40,340,980,340,"#8a6d3b",3); s.r(60,340,600*.29,10,"#c9a26b"); s.t(60+300*.29,368,"pista 600 m",12.5)
    a=[(375,15),(500,24),(1000,59),(2000,129),(3000,199)]; s.p([(X(159),Y(0))]+[(X(d_),Y(h)) for d_,h in a],fecha=False,c=AZ,e=3); s.p([(X(375),Y(0)),(X(375),Y(7))]+[(X(d_),Y(h//2 if h<59 else {59:30,129:65,199:100}[h])) for d_,h in a[1:]]+[(X(3000),Y(0))],"#f6ddd6",VM,2)
    for (d_,h),m in zip(a[1:],(12,30,65,100)): s.l(X(d_),Y(0),X(d_),Y(h),CZ,1,"4 4"); s.t(X(d_)-4,Y(h)-8,f"{h} m",13,"end",True,AZ); s.t(X(d_)-5,Y(m)+18,f"{m} m",12.5,"end",cor=VM); s.t(X(d_),360,f"{d_} m",12.5)
    s.t(120,95,"azul: altura do avião",13,"start",True,AZ); s.t(120,117,"vermelho: obstáculo máximo aceito",13,"start",True,VM); s.t(500,395,"distância contada do início da corrida",12.5); s.salva("pista-e-obstaculos")
def roteiro():
    s=Svg(1000,470,"Roteiro: cada portão precisa ser aprovado para liberar o próximo gasto","Losango = portão. Reprovou, conserta e repete; não pula."); e=[("1. Preparar","planos, aulas de voo,|engenheiro, pista"),("2. Treinar","peças de treino de|solda, cola e cabo"),("3. Motor","comprar, usinar,|montar"),("4. Peças","cauda, nervuras,|longarinas, painéis"),("5. Fuselagem","solda, trem, comandos,|instalações"),("6. Fechar","tela, montagem,|pesagem"),("7. Voar","cadastro, táxi,|piloto experiente")]
    g=["pista e engenheiro definidos","todas as peças de treino aprovadas","10 h de bancada e tração mínima","inspeção com fotos antes de fechar","asa ensaiada a 4 g","peso, CG e lista de liberação"]
    for i,(a,b) in enumerate(e):
        r_,c_=divmod(i,4); x=30+c_*245; y=70+r_*200; s.r(x,y,190,90,"#eef3f9",AZ,2,8); s.t(x+95,y+28,a,15,b=True); [s.t(x+95,y+52+k*18,q,12.5) for k,q in enumerate(b.split("|"))]
        if i<6:
            cx=x+95; s.p([(cx,y+100),(cx+11,y+111),(cx,y+122),(cx-11,y+111)],"#c9772b","#8a4d14",1); w=g[i].split(" "); m=(len(w)+1)//2; s.t(cx,y+140," ".join(w[:m]),12,cor="#8a4d14"); s.t(cx,y+155," ".join(w[m:]),12,cor="#8a4d14")
            if c_<3: s.seta(x+193,y+45,x+241,y+45)
    s.salva("roteiro")
for f in (vistas,propulsao,comparacao,eletrico,combustivel,vn,ensaio,bancada,partes,asa,longarina,solda,unioes,pesagem,pista,roteiro): f()
