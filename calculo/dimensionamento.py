#!/usr/bin/env python3
"""Verificacao de engenharia: celula Legal Eagle XL (LE XL) + motor de moto.
So biblioteca padrao. SI. Itens com H sao HIPOTESES: trocar por medicao.
Uso: python3 calculo/dimensionamento.py > calculo/resultado.txt"""
from math import sqrt, pi, sin, cos, tan, atan2, degrees, asin
G=9.81; RHO0=1.225
# --- celula LE XL (fabricante): 315 in, 55 in, 120,3 ft2, 575 lb
B,C=315*.0254,55*.0254; S=120.3*.092903; AR=B*B/S; MTOW=575*.4536
CLMAX=1.45; E=.75; CD0=.085   # H; CD0 e rendimentos calibrados pela subida publicada do LE original (secao 0)
ES,EN=.55,.60                 # H rendimento helice+corrente, subida / nivelado
PILOTO,EQUIP=100,5; DENS=.74; TANQUE=5*3.785      # L
# --- massas (kg) e bracos (m, a partir do bordo de ataque, + para tras)  H
CELULA={"asas (2)":(28,.60),"montantes":(5,.60),"fuselagem":(18,1.30),"empenagem":(5,3.40),
 "trem principal":(9,.25),"comandos":(2,.90),"banco, cinto, painel":(3,.75),"tanque e linhas":(2,.50)}
MARGEM=4; PIL_X,TANQ_X=.72,.50
MOTORES={ # kg motor / kg reducao+eixo+helice+berco+bateria+escape ; W em subida (5 min) ; W continuo ; rotacao
 "Honda NX4 Falcon 400":(42,19,21.5e3,19e3,6000),"Suzuki GS500":(56,20,29e3,25e3,7500),
 "250 cc (Twister/Fazer)":(33,17,15.5e3,13e3,7000)}
def linha(t): print("\n"+"="*4,t)
def rho(h,t): return 101325*(1-2.25577e-5*h)**5.2559/(287.05*(t+273.15))
def pot(P,r): s=r/RHO0; return P*(s-(1-s)/7.55)
def arrasto(W,V,r,S=S,AR=AR): q=.5*r*V*V; cl=W/(q*S); return q*S*(CD0+cl*cl/(pi*AR*E))
def vs(W,r=RHO0,S=S): return sqrt(2*W/(r*S*CLMAX))
def subida(m,P,r,eta,S=S,AR=AR):
    W=m*G; v0=vs(W,r,S)
    return max(((pot(P,r)*eta-arrasto(W,v,r,S,AR)*v)/W,v) for v in (v0*1.15+.1*i for i in range(120)))
def vmax(m,P,r,eta):
    return max([v/10 for v in range(150,450) if pot(P,r)*eta>=arrasto(m*G,v/10,r)*v/10] or [0])
def tracao0(P,D,r,fm=.75): return fm*(2*r*pi*D*D/4*pot(P,r)**2)**(1/3)
def decolagem(m,P,r,eta,D,mu):
    W=m*G; vl=1.15*vs(W,r); T0=tracao0(P,D,r); T1=pot(P,r)*eta/vl; v=x=0; dt=.02
    while v<vl:
        T=T0+(T1-T0)*v/vl; L=.5*r*v*v*S*.6; Dg=.5*r*v*v*S*.09
        a=(T-Dg-mu*max(W-L,0))/m
        if a<=.05: return None,None
        v+=a*dt; x+=v*dt
    rc,vc=subida(m,P,r,eta); return x, x+15/max(rc/vc,.01) if rc>0 else None

if __name__=="__main__":
    linha("0. VALIDACAO DO MODELO com o Legal Eagle original (publicado: 227 kg, 9,9 m2, 22 kW, subida 1,5 m/s)")
    rc,v=subida(227,22e3,RHO0,.47,9.9,7.16**2/9.9); print(f"  modelo calibrado, helice direta (rend. 0,47): {rc:.1f} m/s a {v*3.6:.0f} km/h")
    print(f"  estol LE XL a {MTOW:.0f} kg: publicado 43 km/h exigiria CLmax {2*MTOW*G/(RHO0*S*(43.5/3.6)**2):.2f}; com CLmax {CLMAX}: {vs(MTOW*G)*3.6:.0f} km/h (usar este)")
    linha("1. ORCAMENTO DE PESO"); base=sum(m for m,_ in CELULA.values()); COMB=TANQUE*DENS
    print(f"  asa {B:.2f} x {C:.3f} m, {S:.2f} m2, alongamento {AR:.2f}; peso maximo {MTOW:.0f} kg")
    print(f"  celula sem motor {base} kg + margem {MARGEM} kg; piloto {PILOTO}; equipamento {EQUIP}; combustivel cheio {TANQUE:.0f} L = {COMB:.0f} kg")
    lim=MTOW-base-MARGEM-PILOTO-EQUIP; print(f"  LIMITE p/ grupo motopropulsor: {lim-COMB:.0f} kg (tanque cheio), {lim-10*DENS:.0f} kg (10 L)")
    linha("2. OPCOES DE MOTOR (redutor + helice 1,60 m, rend. 0,55 subida / 0,60 nivelado)")
    for n,(mm,mr,P,Pc,_) in MOTORES.items():
        vaz=base+MARGEM+mm+mr; mt=vaz+PILOTO+EQUIP+COMB
        print(f"  {n}: motopropulsor {mm+mr} kg, vazio {vaz} kg, decolagem {mt:.0f} kg {'OK' if mt<=MTOW else 'ACIMA DO PESO MAXIMO'}")
        for lab,h,t in (("nivel do mar 15C",0,15),("nivel do mar 35C",0,35),("300 m 30C",300,30),("800 m 30C",800,30)):
            r=rho(h,t); rc,v=subida(mt,P,r,ES); x,x15=decolagem(mt,P,r,ES,1.6,.08)
            print(f"    {lab:17s} estol {vs(mt*G,r)*3.6:.0f} | subida {rc:.1f} m/s a {v*3.6:.0f} | max {vmax(mt,Pc,r,EN)*3.6:.0f} km/h | corrida "+(f"{x:.0f} m, ate 15 m de altura {x15:.0f} m" if x and x15 else "nao decola com margem"))
    P=21.5e3; m=MTOW
    linha("3. TODOS OS CALCULOS SEGUINTES: Falcon a 261 kg")
    r=rho(300,30); T0=tracao0(P,1.6,RHO0); print(f"  tracao estatica estimada {T0:.0f} N = {T0/G:.0f} kgf; minimo aceitavel no ensaio {.9*T0/G:.0f} kgf")
    for mu,l in ((.05,"terra batida"),(.08,"terra fofa/grama"),(.12,"grama alta/terra mole")):
        x,x15=decolagem(m,P,r,ES,1.6,mu); print(f"  300 m 30C, {l}: corrida {x:.0f} m, 15 m de altura {x15:.0f} m, pista x1,5 = {1.5*x15:.0f} m")
    W=m*G; best=max((W/arrasto(W,v/10,RHO0),v/10) for v in range(160,350)); mins=min((arrasto(W,v/10,RHO0)*v/10/W,v/10) for v in range(160,350))
    print(f"  planeio sem motor (helice parada piora ~20%): {best[0]:.1f}:1 a {best[1]*3.6:.0f} km/h; razao minima {mins[0]:.1f} m/s a {mins[1]*3.6:.0f} km/h; de 100 m, com a penalidade, alcanca ~{80*best[0]:.0f} m")
    for vk in (75,80,85):
        pe=arrasto(W,vk/3.6,RHO0)*vk/3.6/EN; lh=pe/1000*.36/DENS; print(f"  cruzeiro {vk} km/h: {pe/1000:.1f} kW, {lh:.1f} L/h, autonomia {TANQUE*.95/lh-.5:.1f} h com 30 min de reserva")
    linha("4. DIAGRAMA V-n (limite +4/-2; ultimo x1,5)"); v1=vs(W); a=2*pi*AR/(AR+2)
    va=v1*2; print(f"  VS {v1*3.6:.0f}  VS(-) ~{sqrt(2*W/(RHO0*S*.9))*3.6:.0f}  VA {va*3.6:.0f} km/h (p/ 4 g)  VNE 129 km/h (80 mph, LE original)")
    muu=2*(W/S)/(RHO0*C*a*G); kg=.88*muu/(5.3+muu)
    for vk in (85,105,129): dn=kg*RHO0*7.5*(vk/3.6)*a/(2*W/S); print(f"  rajada 7,5 m/s a {vk} km/h: n = {1+dn:.1f} / {1-dn:.1f}")
    linha("5. CARGAS NA ASA E NOS MONTANTES"); mw=28
    for n in (4,6,-2,-3):
        w=n*(m-mw)*G/B; L=B/2
        for am in (2.0,2.2,2.4):
            Rs=w*L*L/2/am; ang=atan2(1.25,am); T=Rs/sin(ang)
            print(f"  n={n:+d}, montante a {am} m da raiz: M no ponto {w*(L-am)**2/2:.0f} N.m/lado, forca axial total nos montantes {T:.0f} N ({T/G:.0f} kgf)/lado, compressao na longarina {T*cos(ang):.0f} N")
    L=sqrt(2.2**2+1.25**2); w=-3*(m-mw)*G/B; F=abs(w*(B/2)**2/2/2.2/sin(atan2(1.25,2.2)))*.65
    print(f"  montante dianteiro (65% H) em -3 g ultimo: {F:.0f} N de compressao, comprimento {L:.2f} m")
    for d,t in ((38.1,1.65),(44.5,1.65),(50.8,1.65)):
        I=pi/64*(d**4-(d-2*t)**4); 
        print(f"    tubo 6061-T6 {d}x{t}: Euler sem contramontante {pi**2*68900*I/(L*1000)**2:.0f} N, com contramontante no meio {pi**2*68900*I/(L*500)**2:.0f} N")
    linha("6. ENSAIO ESTATICO (asa invertida, sacos de areia)")
    for n in (2,3,4,6):
        tot=n*(m-mw)-mw; print(f"  n={n}: sacos {tot:.0f} kg no total, {tot/2:.0f} kg por painel")
    f=[]; N=8; L=B/2
    for i in range(N):
        y=(i+.5)/N; f.append(.5*(1+4/pi*sqrt(1-y*y)))
    k=sum(f); 
    for n in (4,6):
        p=(n*(m-mw)-mw)/2; print(f"  n={n}, faixas de {L/N:.2f} m da raiz p/ ponta (kg): "+", ".join(f"{p*x/k:.0f}" for x in f))
    linha("7. REDUCAO (relacoes da Falcon NAO confirmadas: medir girando o motor)")
    prim,g4,g5=2.666,1.120,.892
    for nm,g,z1,z2 in (("4a, 15/15",g4,15,15),("4a, 16/15",g4,16,15),("5a, 15/17",g5,15,17),("5a, 15/18",g5,15,18)):
        i=prim*g*z2/z1; print(f"  {nm}: {i:.2f}:1 -> helice {6000/i:.0f} rpm a 6000; ponta {pi*1.6*6000/i/60:.0f} m/s")
    i=prim*g5*17/15; om=6000/i*2*pi/60; T=20e3/om; Dp=15.875/sin(pi/17); F=T/(Dp/2000); K=3
    print(f"  torque medio na helice {T:.0f} N.m; pico H x{K} = {K*T:.0f} N.m; pinhao 17 dentes D {Dp:.1f} mm; corrente: {F:.0f} N medio, {K*F:.0f} N pico")
    Ih=3.5*1.6**2/12*.7; gyro=Ih*om*1.5; Mb=K*F*.050; M=sqrt(Mb**2+gyro**2); d=30; Z=pi*d**3/32
    vm=sqrt((M*1000/Z)**2+3*(K*T*1000/(2*Z))**2); print(f"  eixo 30 mm: M corrente {Mb:.0f}, M giroscopico {gyro:.0f} N.m, tensao equivalente {vm:.0f} MPa (x1,8 no rasgo/rebaixo = {1.8*vm:.0f})")
    print(f"  rolamento 6206 (C 19,5 kN), carga ~{1.4*F:.0f} N: L10 {(19500/(1.4*F))**3*1e6/(60*6000/i):.0f} h")
    linha("8. CENTRO DE GRAVIDADE (da frente p/ tras, % da corda)")
    me=61; x_alvo=.27*C
    M0=sum(a*b for a,b in CELULA.values())+MARGEM*1.0; m0=base+MARGEM
    mt=m0+me+PILOTO+EQUIP+COMB; xm=(x_alvo*mt-M0-(PILOTO+EQUIP)*PIL_X-COMB*TANQ_X)/me
    print(f"  braco necessario do grupo motopropulsor p/ CG a 27%: {xm:.2f} m (a frente do bordo de ataque)")
    for pil,cb in ((100,TANQUE),(100,2),(70,TANQUE),(70,2),(55,2)):
        mm=m0+me+pil+EQUIP+cb*DENS; x=(M0+me*xm+(pil+EQUIP)*PIL_X+cb*DENS*TANQ_X)/mm; print(f"  piloto {pil} kg, {cb:.0f} L: {mm:.0f} kg, CG {x:.3f} m = {100*x/C:.1f}%")
    print(f"  cada 1 kg a mais no motor desloca o CG {(xm-x_alvo)/mt*100/C:.2f}% da corda")
    linha("9. BERCO DO MOTOR E TREM")
    print(f"  berco ({me} kg), cargas ultimas: vertical 6 g {6*me*G:.0f} N; lateral 2 g {2*me*G:.0f} N; frontal 9 g {9*me*G:.0f} N; tracao x1,5 {1.5*T0:.0f} N; torque {1.5*K*T:.0f} N.m")
    print(f"  trem: toque a 1,5 m/s = {.5*m*2.25:.0f} J; curso p/ 3 g com eficiencia 0,5: {2.25/(2*G*(3*.5-1+2/3))*1000:.0f} mm; carga por roda a 3 g {3*W/2:.0f} N")
