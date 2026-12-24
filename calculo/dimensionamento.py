#!/usr/bin/env python3
"""Verificacao de engenharia, rev. 2: Double Eagle voado por UMA pessoa, motor VW 1835, campo a 900 m.
So biblioteca padrao. SI. H = HIPOTESE: trocar por medicao.
Uso: python3 calculo/dimensionamento.py > calculo/resultado.txt"""
from math import sqrt, pi, sin, cos, atan2
G=9.81; RHO0=1.225; DENS=.74
# Double Eagle (fabricante): 28 ft 3 in, 55 in, 127 ft2, 900 lb, 385 lb vazio, 4 g
B,C=8.61,1.397; S=127*.092903; AR=B*B/S; MPROJ=900*.4536; VAZIO_PUB=385*.4536
MARGEM=14; VAZIO=round(VAZIO_PUB)+MARGEM       # 8% de margem de construcao
PILOTO,EQUIP=100,5; COMB=20; TANQUE=10*3.785   # L
MOP=330                                        # peso maximo adotado para voar sozinho
CLMAX,E,CD0=1.45,.75,.085                      # H
ALT=900
# opcoes: nome, vazio kg, area, along., W subida, W continuo, rend. subida, fm estatico, diam. helice, peso max
XL=(120.3*.092903,5.73)
OPC=[("Legal Eagle XL + Falcon 400 (rev. 1)",137,*XL,21.5e3,19e3,.55,.75,1.60,261),
 ("Legal Eagle XL + GS500",152,*XL,29e3,25e3,.55,.75,1.60,261),
 ("Double Eagle + VW 1600 original",VAZIO,S,AR,33.5e3,29e3,.38,.52,1.57,MPROJ),
 ("Double Eagle + VW 1835, conservador",VAZIO,S,AR,44.7e3,38e3,.38,.52,1.57,MPROJ),
 ("Double Eagle + VW 1835, otimista",VAZIO,S,AR,44.7e3,38e3,.47,.60,1.57,MPROJ),
 ("Double Eagle + GS500 com redução",VAZIO,S,AR,29e3,25e3,.55,.75,1.60,MPROJ)]
def linha(t): print("\n"+"="*4,t)
def rho(h,t): return 101325*(1-2.25577e-5*h)**5.2559/(287.05*(t+273.15))
def pot(P,r): s=r/RHO0; return P*(s-(1-s)/7.55)
def arrasto(W,V,r,S=S,AR=AR): q=.5*r*V*V; cl=W/(q*S); return q*S*(CD0+cl*cl/(pi*AR*E))
def vs(W,r=RHO0,S=S): return sqrt(2*W/(r*S*CLMAX))
def subida(m,P,r,eta,S=S,AR=AR):
    W=m*G; v0=vs(W,r,S)
    return max(((pot(P,r)*eta-arrasto(W,v,r,S,AR)*v)/W,v) for v in (v0*1.15+.1*i for i in range(120)))
def tracao0(P,D,r,fm): return fm*(2*r*pi*D*D/4*pot(P,r)**2)**(1/3)
def vmax(m,P,r,eta): return max([v/10 for v in range(150,500) if pot(P,r)*eta>=arrasto(m*G,v/10,r)*v/10] or [0])
def decolagem(m,P,r,eta,fm,D,mu,S=S,AR=AR):
    W=m*G; vl=1.15*vs(W,r,S); T0=tracao0(P,D,r,fm); T1=min(T0,pot(P,r)*eta/vl); v=x=0; dt=.02
    while v<vl:
        a=(T0+(T1-T0)*v/vl-.5*r*v*v*S*.09-mu*max(W-.5*r*v*v*S*.6,0))/m
        if a<=.05: return None,None
        v+=a*dt; x+=v*dt
    rc,vc=subida(m,P,r,eta,S,AR); return x,(x+15/(rc/vc) if rc>.05 else None)
VW=(44.7e3,.38,.52,1.57)                       # P, rend. subida, fm, D (conservador)
if __name__=="__main__":
    linha("0. VALIDACAO: Double Eagle publicado (408 kg, 45 kW, subida 2,5 m/s)")
    for e in (.38,.47): print(f"  rendimento {e}: {subida(MPROJ,44.7e3,RHO0,e)[0]:.1f} m/s")
    print(f"  estol a 408 kg: publicado 56 km/h; calculado {vs(MPROJ*G)*3.6:.0f} km/h (usar o calculado)")
    for fm in (.52,.60): print(f"  tracao estatica fm {fm}: {tracao0(44.7e3,1.57,RHO0,fm)/G:.0f} kgf (relatos de VW direto: 91 a 113 kgf)")
    linha(f"1. COMPARACAO A {ALT} m, piloto {PILOTO} kg, {COMB} L (XL: 10 L)")
    for n,vz,s,ar,P,Pc,eta,fm,D,mx in OPC:
        l=COMB if "Double" in n else 10; m=vz+PILOTO+EQUIP+l*DENS
        o=[]
        for t in (20,30):
            r=rho(ALT,t); rc,v=subida(m,P,r,eta,s,ar); x,x15=decolagem(m,P,r,eta,fm,D,.08,s,ar); rcc=subida(m,Pc,r,eta,s,ar)[0]
            o.append(f"{t}C: sobe {rc:.1f} (continuo {rcc:.1f}) m/s, rampa {100*rc/v:.0f}%, pista x1,5 {1.5*x15:.0f} m")
        print(f"  {n}: {m:.0f} kg de {mx:.0f}{' ACIMA' if m>mx else ''} | "+" | ".join(o))
    m0=VAZIO+PILOTO+EQUIP+COMB*DENS
    linha(f"2. PESO: vazio {VAZIO} (publicado {VAZIO_PUB:.0f} + {MARGEM}); limite legal 200; com {COMB} L {m0:.0f} kg; tanque cheio {TANQUE:.0f} L {VAZIO+PILOTO+EQUIP+TANQUE*DENS:.0f} kg; maximo adotado {MOP}; projeto {MPROJ:.0f}")
    linha("3. DESEMPENHO CONSERVADOR, Double Eagle + VW 1835"); P,eta,fm,D=VW
    for m in (m0,MOP,375):
        for h,t in ((0,15),(900,15),(900,25),(900,30),(1200,25)):
            r=rho(h,t); rc,v=subida(m,P,r,eta); x,x15=decolagem(m,P,r,eta,fm,D,.08)
            print(f"  {m:.0f} kg, {h} m, {t}C: estol real {vs(m*G,r)*3.6:.0f} km/h | sobe {rc:.1f} m/s, rampa {100*rc/v:.0f}% | corrida {x:.0f} m, 15 m de altura {x15:.0f} m, x1,5 = {1.5*x15:.0f} m")
    for h,t in ((900,20),(900,30)):
        print(f"  velocidade max nivelada continua a {h} m {t}C: {vmax(m0,38e3,rho(h,t),.42)*3.6*sqrt(rho(h,t)/RHO0):.0f} km/h indicada")
    W=m0*G; b=max((W/arrasto(W,v/10,RHO0),v/10) for v in range(160,350)); print(f"  planeio {b[0]:.1f}:1 a {b[1]*3.6:.0f} km/h; com helice parada ~{.8*b[0]:.1f}:1")
    for Pt,l in ((44.7e3,"maxima"),(38e3,"continua")):
        for dT in (0,15):
            h=0
            while subida(m0,Pt,rho(h,15+dT-.0065*h),eta)[0]>.5: h+=20
            print(f"  teto pratico, potencia {l}, dia {'padrao' if not dT else 'quente'}: {h} m")
    for vk in (80,85,90):
        r=rho(1100,20); v=vk/3.6/sqrt(r/RHO0); pe=arrasto(W,v,r)*v/.45; lh=pe/1000*.36/DENS
        print(f"  cruzeiro {vk} km/h indicada a 1100 m: {pe/1000:.0f} kW, {lh:.0f} L/h; 20 L = {20*.95/lh-.5:.1f} h, tanque cheio {TANQUE*.95/lh-.5:.1f} h (+30 min de reserva)")
    linha(f"4. ESTRUTURA a {MOP} kg"); m=MOP; mw=31; v1=vs(m*G)
    print(f"  4 g a {MPROJ:.0f} kg de projeto equivalem a {4*MPROJ/m0:.1f} g a {m0:.0f} kg; VS {v1*3.6:.0f}, VA {2*v1*3.6:.0f} km/h")
    a=2*pi*AR/(AR+2); WS=m0*G/S; mu=2*WS/(RHO0*C*a*G); kg=.88*mu/(5.3+mu)
    for vk in (90,129): print(f"  rajada 7,5 m/s a {vk} km/h, {m0:.0f} kg: +{1+kg*RHO0*7.5*vk/3.6*a/(2*WS):.1f} g")
    for n in (6,-3):
        w=n*(m-mw)*G/B; L=B/2
        for am in (2.2,2.4,2.6):
            Rs=w*L*L/2/am; an=atan2(1.25,am); T=Rs/sin(an); print(f"  n={n:+d}, montante a {am} m: M {w*(L-am)**2/2:.0f} N.m, montantes {T:.0f} N ({T/G:.0f} kgf), compressao na longarina {T*cos(an):.0f} N")
    f=[.5*(1+4/pi*sqrt(1-((i+.5)/8)**2)) for i in range(8)]; k=sum(f)
    for mm in (MOP,MPROJ):
        for n in (2,3,4): p=(n*(mm-mw)-mw)/2; print(f"  ensaio p/ {mm:.0f} kg, n={n}: {p:.0f} kg por painel; faixas de {L/8:.2f} m: "+", ".join(f"{p*x/k:.0f}" for x in f))
    me=85; print(f"  berco, motopropulsor {me} kg: vertical 6 g {6*me*G:.0f}, lateral 2 g {2*me*G:.0f}, frontal 9 g {9*me*G:.0f} N; torque medio {44.7e3/(3400*pi/30):.0f} N.m")
    print(f"  trem, 1,5 m/s a {MOP} kg: {.5*MOP*2.25:.0f} J; ponta da helice 1,57 m a 3400 rpm {pi*1.57*3400/60:.0f} m/s")
