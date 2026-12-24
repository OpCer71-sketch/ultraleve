# Ensaios e controle de qualidade

Reprovou, pare. Não existe "quase passou". Fotografe tudo, assine e date. Cada ensaio crítico precisa de **duas pessoas**, uma delas que não tenha feito a peça.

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

![](../desenhos/08-bancada.svg)

Com a hélice, o berço e os coxins definitivos.

| Fase | Duração | Regime |
|---|---|---|
| 1 | 1 h | Marcha lenta a 3.000 rpm, variando. Trocar o óleo e procurar limalha |
| 2 | 2 h | 3.500 a 4.500 rpm |
| 3 | 2 h | 5.000 a 5.500 rpm |
| 4 | 1 h | **Contínua, a 5.800 rpm** |
| 5 | 1 h | 10 ciclos: 5 min em potência máxima, 1 min em marcha lenta |
| 6 | 2 h | 5.200 rpm, regime de cruzeiro |
| 7 | 1 h | Inclinado 15° com a frente para cima e depois para baixo, 30 min cada, a 5.500 rpm |

**Aprovado:** sem falha, temperatura até 200 °C (220 °C por 5 min), sem trinca, sem vazamento, corrente sem alongamento anormal. No fim: líquido penetrante no eixo e no berço, óleo sem limalha.

**Tração estática:** mínimo de 91 kgf. Medir 3 vezes.

**Vazão de combustível:** com o avião em atitude de subida e pouco combustível, colher na entrada do carburador. Mínimo de 15 L/h, mais de 1,5 vez o consumo máximo.

## 6. Ensaio estático da asa

![](../desenhos/07-ensaio-da-asa.svg)

Antes da tela, com a asa, os montantes e os parafusos reais.

| Fator | Sacos por painel | Raiz → ponta, faixas de 0,5 m (kg) |
|---|---|---|
| 2 g | 219 kg | proporcional |
| 3 g | 335 kg | proporcional |
| **4 g (limite)** | **452 kg** | 64, 63, 62, 60, 58, 54, 49, 41 |
| 6 g (último) | 684 kg | 97, 96, 94, 92, 88, 82, 74, 62 |

1. Medir a flecha das pontas sem carga.
2. Carregar até 1 g, descarregar e zerar, para acomodar as folgas.
3. Carregar em etapas de 2, 3 e 4 g, alternando os lados. Medir em cada uma.
4. Manter 4 g por 3 min. Descarregar.
5. **Aprovado:** flecha residual até 5% da máxima, sem estalo, trinca, cola aberta ou furo ovalizado.

**A asa que vai voar não é levada a 6 g.** Esse ensaio, se o engenheiro pedir, usa um painel feito só para isso.

**Carga negativa:** asa na posição normal, 2 g, com 438 kg no total (219 kg por painel), para comprovar os montantes à compressão. Ninguém embaixo.

## 7. Trem

Avião com lastro até 261 kg, em atitude de três pontos. Soltar de 11,5 cm de altura, que equivale a tocar a 1,5 m/s. **Aprovado:** sem deformação permanente.

## 8. Pesagem e CG

Avião nivelado em atitude de voo, sem combustível, uma balança em cada roda. Distâncias medidas do bordo de ataque, positivas para trás.

CG = (soma de peso x distância) ÷ peso total. Percentual = CG ÷ 1,397 m x 100

| Item | Peso (kg) | Distância (m) | Momento |
|---|---|---|---|
| Roda esquerda | | | |
| Roda direita | | | |
| Bequilha | | | |
| **Vazio** | | | |
| Piloto | | | |
| Combustível | | | |
| **Total** | | | |

Calcular para piloto mais leve e mais pesado, com tanque cheio e vazio. Todos dentro da faixa dos planos.

## 9. Ficha de inspeção (copie uma para cada peça)

| Campo | |
|---|---|
| Peça e número | |
| Material, lote, nota fiscal | |
| Data e quem fez | |
| Medidas conferidas | |
| Resultado do ensaio | |
| Fotos (arquivo) | |
| Inspetor 1 | |
| Inspetor 2 | |
| Aprovado / reprovado | |

## 10. Liberação para o primeiro voo

- [ ] Relatório do engenheiro assinado
- [ ] Solda, madeira, cola e compensado aprovados
- [ ] Asa ensaiada a +4 g e -2 g
- [ ] Comandos ensaiados, sentido conferido por duas pessoas
- [ ] Motor com 10 h de bancada e tração de 91 kgf ou mais
- [ ] Vazão de combustível de 15 L/h ou mais
- [ ] Trem ensaiado
- [ ] Peso até 261 kg e CG na faixa
- [ ] Todos os parafusos lacrados e contrapinos conferidos
- [ ] Cadastro do avião e do piloto emitidos
- [ ] Piloto experiente, equipe de solo, extintor, ambulância ou hospital definidos
