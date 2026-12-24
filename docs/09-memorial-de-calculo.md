# Memorial de cálculo

Todos os números saem de `calculo/dimensionamento.py`. A saída completa está em `calculo/resultado.txt`. Documento técnico, para o engenheiro: o construtor não precisa dele para trabalhar. Verificação preliminar: não substitui a revisão de um engenheiro habilitado.

## 1. Método e validade

- Arrasto: CD = 0,085 + CL²/(π · A · 0,75). CLmax de 1,45. Potência corrigida pela densidade do ar.
- **Comparação com o publicado:** o Double Eagle, a 408 kg, sobe 2,5 m/s segundo a Aeropedia. O modelo dá 1,8 m/s com rendimento de hélice de 0,47 e 0,8 m/s com 0,38. As duas hipóteses são, portanto, mais pessimistas que o publicado.
- **Este memorial usa a pior, 0,38**, porque ela combina com relatos de tração de motores VW em tração direta.
- O estol publicado, 56 km/h, não fecha com a asa. Calculado: 70 km/h a 408 kg. Usar o calculado.

## 2. Alternativas a 900 m de altitude

Piloto de 100 kg. Double Eagle com 20 L, Legal Eagle XL com 10 L. Mínimo do projeto: 1,2 m/s.

| Opção | Peso / máximo | Subida 20 °C | Subida 30 °C | Pista x 1,5, 30 °C | Resultado |
|---|---|---|---|---|---|
| Legal Eagle XL + Falcon 400 | 249 / 261 kg | 1,1 | 0,9 | 682 m | Reprovado |
| Legal Eagle XL + GS500 | 264 / 261 kg | 2,2 | 1,9 | 396 m | Acima do peso |
| Double Eagle + VW 1600 original | 309 / 408 kg | 0,5 | 0,3 | 2.012 m | Reprovado |
| **Double Eagle + VW 1835, conservador** | 309 / 408 kg | **1,7** | **1,5** | 563 m | **Escolhido** |
| Double Eagle + VW 1835, otimista | 309 / 408 kg | 2,9 | 2,6 | 360 m | Referência |
| Double Eagle + GS500 com redução | 309 / 408 kg | 1,4 | 1,2 | 648 m | No limite; reserva |

![](../desenhos/comparacao-de-motores.svg)

Motor Subaru 2.5: descartado. Instalado, com radiador e redução, pesaria por estimativa 150 kg ou mais, e o avião passaria de 200 kg vazio.

O Cabin Eagle, do mesmo fabricante, pesa 221 kg vazio e passa do limite legal de 200 kg.

## 3. Peso

| Item | kg |
|---|---|
| Vazio publicado (célula e motor) | 175 |
| Margem de construção | 14 |
| **Vazio previsto** (limite legal: 200) | **189** |
| Piloto vestido | 100 |
| Equipamento | 5 |
| Gasolina, 20 L | 15 |
| **Decolagem** | **309** |
| Com tanque cheio, 38 L | 322 |
| Máximo adotado | 330 |
| Máximo de projeto do fabricante | 408 |

## 4. Desempenho conservador

| Peso | Campo | Subida | Corrida no solo | Até 15 m de altura | Pista x 1,5 |
|---|---|---|---|---|---|
| 309 kg | nível do mar, 15 °C | 2,6 m/s | 94 m | 204 m | 307 m |
| 309 kg | 900 m, 15 °C | 1,8 m/s | 133 m | 302 m | 454 m |
| 309 kg | 900 m, 25 °C | 1,6 m/s | 150 m | 349 m | 523 m |
| 309 kg | 900 m, 30 °C | 1,5 m/s | 159 m | 375 m | 563 m |
| 309 kg | 1.200 m, 25 °C | 1,3 m/s | 171 m | 412 m | 618 m |
| 330 kg | 900 m, 25 °C | 1,2 m/s | 188 m | 466 m | 699 m |
| 330 kg | 900 m, 30 °C | 1,1 m/s | 200 m | 510 m | 765 m |
| 375 kg (dois ocupantes) | 900 m, 25 °C | 0,4 m/s | 305 m | 1.133 m | **proibido** |

Terra fofa ou grama, sem vento. **Acima de 25 °C, a 900 m, não passar de 309 kg.**

- Teto prático com potência contínua: 2.060 m em dia padrão e 1.540 m em dia quente, a partir do nível do mar.
- Velocidade máxima nivelada a 900 m: cerca de 90 km/h indicada.
- Planeio: 6,6:1 a 69 km/h. Com a hélice parada, cerca de 5,3:1.
- Consumo a 80 km/h: 12 L/h.

## 5. Envelope de voo

Limite de +4 g e -2 g; último de +6 g e -3 g. Os 4 g do fabricante, a 408 kg, equivalem a 5,3 g de sustentação a 309 kg. **Não use essa folga para manobrar:** o motor, o banco e as ferragens continuam limitados a 4 g. A rajada de 7,5 m/s a 129 km/h dá +2,5 g.

![](../desenhos/envelope-de-voo.svg)

## 6. Cargas na asa e nos montantes, a 330 kg

Valores últimos, **por lado**, somando as duas longarinas. A posição do montante está nos planos.

| Fator | Montante até a raiz | Momento na longarina | Força nos montantes | Compressão na longarina |
|---|---|---|---|---|
| +6 g | 2,2 m | 4.529 N·m | 17.428 N (1.777 kgf) | 15.153 N |
| +6 g | 2,4 m | 3.709 N·m | 17.085 N (1.742 kgf) | 15.153 N |
| +6 g | 2,6 m | 2.971 N·m | 16.813 N (1.714 kgf) | 15.153 N |
| -3 g | 2,2 m | -2.264 N·m | -8.714 N | -7.576 N |
| -3 g | 2,4 m | -1.854 N·m | -8.542 N | -7.576 N |
| -3 g | 2,6 m | -1.486 N·m | -8.407 N | -7.576 N |

Use o tubo de montante e o **contramontante** dos planos. Sem o contramontante, o montante pode flambar em carga negativa.

## 7. Motor, berço e trem

| Item | Valor |
|---|---|
| Torque médio na hélice, 3.400 rpm | 126 N·m |
| Ponta da hélice de 1,57 m a 3.400 rpm | 279 m/s: não aumentar o diâmetro |
| Berço, vertical a 6 g (motopropulsor de 85 kg) | 5.003 N |
| Berço, lateral a 2 g | 1.668 N |
| Berço, frontal a 9 g | 7.505 N |
| Trem, energia a 1,5 m/s | 371 J |

## 8. Centro de gravidade

O motor é o previsto nos planos, na posição prevista. **Siga a faixa de CG dos planos** e confira pela pesagem do [documento 06](06-ensaios.md). Não calculei os braços porque o fabricante não os publica.

## 9. O que este memorial não cobre

Fuselagem, ferragens e berço (cobertos pelos planos), fadiga, vibração do conjunto motor e hélice, vibração aeroelástica e qualidades de voo.
