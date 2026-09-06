# Deck Building (MTG Commander)

Repositório de construção de decks de Commander assistida por agente. Cada deck
vive em `decks/<slug>/` e a metodologia mora na skill `mtg-consultant`.
Este arquivo é **glossário** — não é spec, não guarda número nem decisão de
implementação. Os números estão em `references/proportions.md`.

## Language

### Classificação de cartas

As três classificações abaixo são **independentes** e respondem perguntas
diferentes. Nenhuma implica a outra.

**Categoria**:
A função estrutural que a carta ocupa no template 38/10/12/12/6/30. É uma
**lista**, com a função principal em primeiro; entradas seguintes são
double-duty declarado.
_Avoid_: tipo, bucket, função

**Eixo**:
Uma subdivisão **do plano** do deck — "uma coisa que este deck precisa fazer
repetidamente" (ABRIDOR, LANDFALL, BLINDAGEM). É uma lista, principal em
primeiro. Ter eixo **não** concede categoria nenhuma.
_Avoid_: sub-eixo, sub-rótulo, tema, arquétipo

**Papel**:
O **modo** como um eixo serve o plano: `enabler`, `payoff` ou `enhancer`.
Declarado no eixo, nunca na carta.
_Avoid_: função, role, tipo de plan card

**Plan Card**:
A categoria residual: carta cuja **única** função estrutural é servir o plano.
Uma carta de ramp com landfall serve o plano e **não** é Plan Card — é Ramp com
eixo.
_Avoid_: carta de sinergia, carta do plano, deck core

**Infraestrutura**:
Carta sem eixo e sem papel — serve a estrutura, não o plano (Arcane Signet,
Command Tower).

### Contagem e calibração

**Double-duty**:
Uma carta que cumpre mais de uma função estrutural real e por isso aparece em
mais de uma categoria. Só vale se o segundo uso for acessível numa partida
típica, sem condição rara nem custo proibitivo.
_Avoid_: overlap, multi-categoria

**Orçamento de double-duty**:
As 8 cartas de folga do template (108 − 100). Saldo muito acima de 8 indica
metas batidas no papel, não na mesa.

**Contagem principal / contagem efetiva**:
Principal conta só o índice 0 de `categoria`; efetiva conta a lista inteira. A
referência 38/10/12/12/6/30 é comparada com a **efetiva**; a principal existe
para expor categoria que só fecha graças a double-duty.

**Alvo**:
A meta que **este** deck declara para uma categoria ou eixo, com o gatilho que a
justifica. Vive no bloco `calibracao` do `deck.yaml`. Convive com a referência
CZ, nunca a apaga.
_Avoid_: meta, target, número do deck

**Gatilho de desvio**:
A justificativa que transforma um desvio em decisão. Desvio sem gatilho
declarado é acidente — é a única coisa que o relatório precisa cobrar.

**Régua de cópias**:
Quantas cópias funcionais um eixo precisa para ser visto na sua janela
(early 12 / mid 8 / late 5–6).

**Sobreposição de eixos**:
Quantas cartas dois eixos compartilham. Alta sobreposição significa um motor
contado duas vezes, não dois motores.

**Musa**:
A carta, combo ou conceito que é o motor criativo do deck — o contrato escrito
antes da primeira carta escolhida.
