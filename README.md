# Ultraleve para uma pessoa, com motor VW a ar

![O avião na pista](imagens/aviao-na-pista.jpg)
*Ilustração gerada por IA. Não usar como referência de construção.*

Manual em português para construir um **Double Eagle** com motor de Fusca ampliado para 1835 cc, para piloto de até 100 kg, operando a cerca de 900 m de altitude. Escrito para quem nunca construiu um avião.

> ⚠️ **Projeto preliminar, não ensaiado.** Voar em aeronave experimental pode matar. Nada aqui está liberado para voo sem os planos originais, a revisão de um engenheiro habilitado, todos os ensaios e um piloto formado.

## Baixar em PDF

- 📘 **[Manual completo](pdf/manual-ultraleve.pdf)**
- 📋 **[Fichas de oficina](pdf/fichas-de-oficina.pdf)**, para imprimir e preencher

## Ler aqui

| Documento | Para quê |
|---|---|
| [01 Comece aqui](docs/01-comece-aqui.md) | O avião, quem faz o quê, roteiro, custos e pendências |
| [02 Oficina e técnicas](docs/02-oficina-e-tecnicas.md) | Ferramentas, madeira, cola, solda, parafusos, cabos e peças de treino |
| [03 Materiais e compras](docs/03-materiais-e-compras.md) | O que comprar, onde, e o que pode vir de desmanche |
| [04 Motor](docs/04-motor.md) | Usinar, montar e regular o VW 1835 |
| [05 Construção da célula](docs/05-celula.md) | Cauda, asas, fuselagem, comandos e tela, passo a passo |
| [06 Ensaios](docs/06-ensaios.md) | Provar que cada parte aguenta, pesar e achar o CG |
| [07 Voo e manutenção](docs/07-voo-e-manutencao.md) | Limites, velocidades, emergências e revisões |
| [08 Legislação, piloto e pista](docs/08-legislacao-piloto-e-pista.md) | Cadastro, formação e escolha do terreno |
| [09 Memorial de cálculo](docs/09-memorial-de-calculo.md) | Para o engenheiro |
| [10 Glossário](docs/10-glossario.md) | Os termos, em linguagem simples |

Os planos do avião têm direitos autorais e **não estão aqui**: compre em [legaleagleairplane.com](https://legaleagleairplane.com/shop/).

## Pastas

| Pasta | Conteúdo |
|---|---|
| `docs/` | Textos. **É aqui que se edita** |
| `pdf/` | Gerado a partir de `docs/`. Não editar |
| `desenhos/` | Gerado por `ferramentas/gerar_desenhos.py`. Não editar |
| `imagens/` | Ilustrações geradas por IA, só para dar uma ideia do avião pronto |
| `calculo/` | Programa de cálculo e seu resultado |
| `ferramentas/` | Geradores de desenhos e PDFs |

Para atualizar tudo, em Linux, com Python 3 e Google Chrome:

```
pip install markdown
python3 calculo/dimensionamento.py > calculo/resultado.txt
python3 ferramentas/gerar_desenhos.py
python3 ferramentas/gerar_pdfs.py
```
