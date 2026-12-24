# Memorial de cálculo

Todos os números saem de `calculo/dimensionamento.py`. Mude as hipóteses no início do arquivo e rode de novo. A saída completa está no Anexo A.

## 1. Método e validade

- Arrasto parabólico: CD = 0,085 + CL²/(π · A · 0,75). Asa retangular, CLmax 1,45.
- Potência corrigida pela densidade do ar (fórmula de Gagg e Ferrar).
- **Validação:** com hélice direta e rendimento de 0,47, o modelo dá 1,6 m/s para o Legal Eagle original. O publicado é 1,5 m/s. O arrasto e o rendimento foram ajustados para isso.
- O estol publicado para o XL (43 km/h) exigiria CLmax de 2,56, impossível para uma asa sem flapes. Adotado: **58 km/h**.

Estes cálculos são uma verificação preliminar. Não substituem a revisão de um engenheiro habilitado.

## 2. Orçamento de peso

| Grupo | Massa (kg) | Situação |
|---|---|---|
| Asas (2 painéis) | 28 | Kitplanes: cerca de 30 lb por painel |
| Montantes | 5 | estimativa |
| Fuselagem | 18 | estimativa |
| Empenagem | 5 | estimativa |
| Trem principal | 9 | estimativa |
| Comandos | 2 | estimativa |
| Banco, cinto, painel | 3 | estimativa |
| Tanque e linhas | 2 | estimativa |
| Margem de construção | 4 | reserva |
| Motor Falcon | 42 | **hipótese, pesar** |
| Redução, eixo, hélice, berço, escape, bateria, óleo | 19 | **hipótese, pesar** |
| **Vazio** | **137** | limite legal: 200 |
| Piloto vestido | 100 | requisito |
| Equipamento | 5 | |
| Gasolina, 19 L | 14 | |
| **Decolagem** | **256** | máximo: 261 |

Sobram 5 kg. **Cada grama conta.** O limite para o grupo motopropulsor é 66 kg com tanque cheio ou 72 kg com 10 L.

## 3. Escolha do motor

| Motor | Conjunto (kg) | Decolagem (kg) | Subida ao nível do mar, 15 °C | Subida a 300 m, 30 °C | Resultado |
|---|---|---|---|---|---|
| **Honda NX4 Falcon 400** | 61 | 256 | 1,8 m/s | 1,2 m/s | **Escolhido** |
| Suzuki GS500 | 76 | 271 | 3,0 m/s | 2,3 m/s | Acima do peso máximo. Só serve se o conjunto real couber em 66 kg, ou 72 kg voando com 10 L |
| 250 cc (Twister, Fazer) | 50 | 245 | 0,7 m/s | 0,2 m/s | **Reprovado: não sobe com segurança** |

Motores de 125 a 300 cc não servem, por mais fáceis que sejam de achar. A Falcon tem a mesma classe de potência do motor original, e por isso a subida é modesta. Critério de operação: **não voar se a subida prevista for menor que 1,2 m/s.** Isso limita o avião a pistas de até uns 300 m de altitude em dia quente.

## 4. Desempenho com a Falcon a 261 kg

| Pista a 300 m, 30 °C, sem vento | Corrida no solo | Até 15 m de altura | Pista com margem 1,5 |
|---|---|---|---|
| Terra batida | 110 m | 366 m | 549 m |
| Terra fofa ou grama | 125 m | 381 m | 572 m |
| Grama alta ou terra mole | 153 m | 409 m | 614 m |

- Tração estática prevista: 987 N (101 kgf). Mínimo aceitável no ensaio: 91 kgf.
- Planeio sem motor: 6,3:1 a 67 km/h. A hélice parada piora isso em cerca de 20%: de 100 m de altura, alcance de uns 500 m sem vento.
- Consumo a 80 km/h: 7,8 L/h.

## 5. Envelope de voo

Fatores limite: +4 g e -2 g. Fator de segurança de 1,5, ou seja, +6 g e -3 g no último. Uma rajada de 7,5 m/s na VNE produz +2,5 g, dentro do limite.

![](../desenhos/06-envelope-vn.svg)

## 6. Cargas na asa e nos montantes

A posição exata do montante está nos planos. Use a linha correspondente. Valores **por lado**:

| Fator | Distância do montante à raiz | Momento na longarina, no ponto do montante | Força total nos montantes | Compressão na longarina |
|---|---|---|---|---|
| +6 g último | 2,0 m | 3.427 N·m | 12.930 N (1.318 kgf) | 10.964 N |
| +6 g último | 2,2 m | 2.776 N·m | 12.611 N (1.285 kgf) | 10.964 N |
| +6 g último | 2,4 m | 2.194 N·m | 12.362 N (1.260 kgf) | 10.964 N |
| -3 g último | 2,0 m | -1.714 N·m | -6.465 N | -5.482 N |
| -3 g último | 2,2 m | -1.388 N·m | -6.305 N | -5.482 N |
| -3 g último | 2,4 m | -1.097 N·m | -6.181 N | -5.482 N |

Momentos e forças somam as duas longarinas. Em ângulo de ataque alto, considerar 70% na dianteira.

### Flambagem do montante em carga negativa

Montante dianteiro com 65% da carga: 4.098 N de compressão, comprimento de 2,53 m, tubo de alumínio 6061-T6.

| Tubo (diâmetro x parede) | Sem contramontante | Com contramontante no meio |
|---|---|---|
| 38,1 x 1,65 mm | 3.340 N: **flamba** | 13.358 N |
| 44,5 x 1,65 mm | 5.423 N | 21.690 N |
| 50,8 x 1,65 mm | 8.180 N | 32.721 N |

O contramontante faz parte da estrutura. **Nunca voar sem ele.** Use o tubo dos planos.

## 7. Redução e eixo

| Item | Resultado |
|---|---|
| Relação alvo | 2,7 a 2,85:1, com hélice de 2.100 a 2.230 rpm a 6.000 rpm do motor |
| Velocidade da ponta da hélice (1,60 m) | 176 a 187 m/s, adequada |
| Torque médio na hélice | 86 N·m |
| Torque de pico (hipótese: 3 vezes) | 257 N·m |
| Força na corrente | 1.986 N média, 5.958 N de pico |
| Tensão no eixo de 30 mm com concentração | 281 MPa |
| Vida do rolamento 6206 (L10) | 2.583 h |

O aço SAE 4140 beneficiado escoa bem acima de 600 MPa, o que dá fator maior que 2 no escoamento. **A vida em fadiga e a vibração torcional não foram calculadas.** Por isso existem o ensaio de 10 h e a inspeção do eixo por líquido penetrante.

## 8. Centro de gravidade

Referência: bordo de ataque da asa. Positivo para trás. Faixa provisória: 20% a 30% da corda. **Prevalece a faixa dos planos.**

| Condição | Peso | CG |
|---|---|---|
| Piloto 100 kg, 19 L | 256 kg | 27,0% |
| Piloto 100 kg, 2 L | 243 kg | 26,5% |
| Piloto 70 kg, 19 L | 226 kg | 23,7% |
| Piloto 70 kg, 2 L | 213 kg | 23,0% |
| Piloto 55 kg, 2 L | 198 kg | 20,9% |

- O CG do grupo motopropulsor deve ficar cerca de **0,94 m à frente** do bordo de ataque. Ajuste pelo comprimento do berço, depois de pesar o motor.
- Cada quilo a mais no motor leva o CG 0,37% da corda para a frente.

## 9. Berço do motor e trem

| Caso (carga última, motopropulsor de 61 kg) | Valor |
|---|---|
| Vertical, 6 g | 3.590 N |
| Lateral, 2 g | 1.197 N |
| Frontal, 9 g (acidente: o motor não pode vir para o piloto) | 5.386 N |
| Tração x 1,5 | 1.480 N |
| Torque | 386 N·m |

Combinar vertical, tração e torque. Trem: absorver 293 J (toque a 1,5 m/s). Com eficiência de 0,5 e 3 g, são necessários 98 mm de curso.

## 10. O que este memorial não cobre

Fuselagem e ferragens (cobertas pelos planos, para o motor original), desenho final do berço, vibração torcional, vibração aeroelástica com o motor novo, fadiga e qualidades de voo. O engenheiro responsável deve avaliar esses itens, principalmente o efeito do motor diferente sobre a fuselagem.

## Anexo A. Saída completa do programa

<!--RESULTADO-->
