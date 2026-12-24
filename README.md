# Ultraleve para uma pessoa, com motor VW a ar

Documentação para construir um avião ultraleve para piloto de até 100 kg, operando a cerca de 900 m de altitude: célula do **Double Eagle** (planos comprados do fabricante), voada por uma pessoa, com motor **VW a ar de 1835 cc**.

![](desenhos/03-comparacao.svg)

> **Projeto preliminar, não ensaiado.** Voar em aeronave experimental pode matar. Nada aqui está liberado para voo sem revisão de engenheiro habilitado, os ensaios do documento 05 e um piloto formado.

| Nº | Documento | PDF |
|---|---|---|
| 00 | [Guia mestre](docs/00-guia-mestre.md) (comece aqui) | [PDF](pdf/00-guia-mestre.pdf) |
| 01 | [Memorial de cálculo](docs/01-memorial-de-calculo.md) | [PDF](pdf/01-memorial-de-calculo.pdf) |
| 02 | [Motor VW 1835](docs/02-motor-vw.md) | [PDF](pdf/02-motor-vw.pdf) |
| 03 | [Construção da célula](docs/03-construcao-da-celula.md) | [PDF](pdf/03-construcao-da-celula.pdf) |
| 04 | [Materiais e compra em desmanche](docs/04-materiais-e-compras.md) | [PDF](pdf/04-materiais-e-compras.pdf) |
| 05 | [Ensaios e qualidade](docs/05-ensaios-e-qualidade.md) | [PDF](pdf/05-ensaios-e-qualidade.pdf) |
| 06 | [Manual de voo e manutenção](docs/06-manual-de-voo-e-manutencao.md) | [PDF](pdf/06-manual-de-voo-e-manutencao.pdf) |
| 07 | [Legislação e formação do piloto](docs/07-legislacao-e-formacao.md) | [PDF](pdf/07-legislacao-e-formacao.pdf) |
| 08 | [Caderno de desenhos](docs/08-caderno-de-desenhos.md) | [PDF](pdf/08-caderno-de-desenhos.pdf) |

Tudo em um arquivo: [ultraleve-completo.pdf](pdf/ultraleve-completo.pdf)

Os planos do Double Eagle têm direitos autorais e **não** estão aqui. Compre em [legaleagleairplane.com](https://legaleagleairplane.com/shop/).

## Refazer os cálculos e os PDFs

```
python3 calculo/dimensionamento.py > calculo/resultado.txt
python3 ferramentas/gerar_desenhos.py
pip install markdown && python3 ferramentas/gerar_pdfs.py   # precisa do Google Chrome e do pdfunite
```

Versão anterior (Legal Eagle XL com Falcon 400): marca `v1-legal-eagle-xl`.
