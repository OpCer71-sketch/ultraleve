# Ensaios

Reprovou, pare. Não existe "quase passou". Fotografe, date e assine nas [fichas de oficina](fichas-de-oficina.md). Todo ensaio tem uma segunda pessoa, que não fez a peça.

**Meça antes, durante e depois.** O que importa é se a peça volta ao lugar.

## 1. Corpos de prova de solda

Fazer 5 juntas em T e 5 de topo, com o mesmo tubo e a mesma posição da fuselagem.

- Dobrar com alavanca até deformar. **Aprovado:** o tubo amassa ou rasga fora da solda.
- Cortar 2 juntas e observar. **Aprovado:** penetração completa, sem poros nem trinca.
- Repetir a cada sessão nova de solda, com 1 junta.

## 2. Madeira

10 corpos de 20 x 20 x 300 mm, do mesmo lote. Apoios a 280 mm, carga no meio.

Tensão (MPa) = 3 · F · 280 / (2 · 20 · 20²), com F em newtons.

**Aprovado:** todos com pelo menos 65 MPa, ou seja, quebram com 126 kgf ou mais, em ruptura fibrosa. Ruptura lisa reprova o lote.

## 3. Cola e compensado

- **Cola:** 5 blocos sobrepostos por lote, rompidos após 7 dias. Aprovado: rompe a madeira em pelo menos 75% da área, não a cola.
- **Compensado:** amostra fervida 4 h, seca e fervida mais 4 h. Aprovado: sem descolamento.

## 4. Comandos

Superfícies travadas no batente. Aplicar no comando e manter 1 min:

| Comando | Carga proposta |
|---|---|
| Manche, profundor | 45 kgf |
| Manche, aileron | 30 kgf |
| Cada pedal | 60 kgf |

**Aprovado:** nada cede, cabo não sai da roldana e o curso continua livre com a estrutura carregada.

## 5. Motor em bancada: 10 horas

**Preparação:** carrinho ou suporte pesado e ancorado, protetor atrás do operador, extintor, área isolada com fita. Uma pessoa opera, outra só vigia e corta a ignição.

![](../desenhos/ensaio-de-tracao.svg)

Com a hélice, o berço e os coxins definitivos.

| Fase | Duração | Regime |
|---|---|---|
| 1 | 1 h | 1.500 a 2.000 rpm, variando. Trocar o óleo e procurar limalha |
| 2 | 2 h | 2.000 a 2.600 rpm |
| 3 | 2 h | 2.600 a 3.000 rpm |
| 4 | 1 h | **Contínua, a 3.100 rpm** |
| 5 | 1 h | 10 ciclos: 5 min em potência máxima, 1 min em marcha lenta |
| 6 | 2 h | 2.900 rpm, regime de cruzeiro |
| 7 | 1 h | Inclinado 15° com a frente para cima e depois para baixo, 30 min cada, a 3.000 rpm |

**Aprovado:** sem falha, cabeçotes até 200 °C (230 °C por 5 min), óleo até 110 °C, pressão estável, sem trinca nem vazamento. No fim: compressão igual nos quatro cilindros, berço e cubo inspecionados com líquido penetrante, óleo sem limalha.

**Tração estática:** mínimo de 98 kgf a 900 m e 20 °C, ou 112 kgf ao nível do mar a 15 °C. Outros casos no [documento 04](04-motor.md). Medir 3 vezes. **Reprovou: não comece o avião.**

**Vazão de combustível:** com o avião em atitude de subida e pouco combustível, colher na entrada do carburador. Mínimo de 33 L/h, 1,5 vez o consumo máximo.

## 6. Ensaio estático da asa

![](../desenhos/ensaio-da-asa.svg)

Antes da tela, com a asa, os montantes e os parafusos reais.

| Fator | Sacos por painel | Raiz → ponta, faixas de 0,54 m (kg) |
|---|---|---|
| 2 g, a 330 kg | 284 kg | 40, 40, 39, 38, 36, 34, 31, 26 |
| 3 g, a 330 kg | 433 kg | 61, 61, 60, 58, 55, 52, 47, 39 |
| **4 g, a 330 kg (obrigatório)** | **582 kg** | 82, 82, 80, 78, 75, 70, 63, 52 |
| 4 g, a 408 kg (só se quiser usar o peso de projeto) | 739 kg | 105, 104, 102, 99, 95, 89, 80, 66 |

1. Medir a flecha das pontas sem carga.
2. Carregar até 1 g, descarregar e zerar, para acomodar as folgas.
3. Carregar em etapas de 2, 3 e 4 g, alternando os lados. Medir em cada uma.
4. Manter 4 g por 3 min. Descarregar.
5. **Aprovado:** flecha residual até 5% da máxima, sem estalo, trinca, cola aberta ou furo ovalizado.

**A asa que vai voar não é levada a 6 g.** Esse ensaio, se o engenheiro pedir, usa um painel feito só para isso.

**Carga negativa:** asa na posição normal, 2 g, com 567 kg no total (284 kg por painel), para comprovar os montantes à compressão. Ninguém embaixo.

## 7. Trem

Avião com lastro até 330 kg, em atitude de três pontos. Soltar de 11,5 cm de altura, que equivale a tocar a 1,5 m/s. **Aprovado:** sem deformação permanente.

## 8. Pesagem e CG

Avião nivelado em atitude de voo, sem combustível, uma balança em cada roda. Distâncias medidas do bordo de ataque, positivas para trás.

CG = (soma de peso x distância) ÷ peso total. Percentual = CG ÷ 1,397 m x 100

![](../desenhos/pesagem.svg)

Exemplo, com os números inventados do desenho:

| Item | Peso (kg) | x Distância (m) | = Momento |
|---|---|---|---|
| Duas rodas da frente | 183,0 | 0,08 | 14,6 |
| Bequilha | 6,0 | 4,20 | 25,2 |
| **Vazio** | **189,0** | | **39,8** |
| Piloto e equipamento | 105,0 | 0,70 | 73,5 |
| Combustível, 20 L | 15,0 | 0,50 | 7,5 |
| **Total** | **309,0** | | **120,8** |

CG = 120,8 ÷ 309 = 0,391 m. Percentual = 0,391 ÷ 1,397 x 100 = **28%**. Compare com a faixa dos planos.

Refaça a conta para o piloto mais leve e o mais pesado, com tanque cheio e vazio. **CG fora da faixa é proibido voar:** atrás demais, o avião fica incontrolável. Corrija mudando a bateria de lugar ou com lastro fixo e aprovado, nunca com peso solto.

## 9. Liberação para o primeiro voo

Preencha a lista de liberação das [fichas de oficina](fichas-de-oficina.md). Um item em branco impede o voo.
