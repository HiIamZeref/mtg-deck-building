# Musa — Sephiroth, Fabled SOLDIER (versão SUPERNOVA)

> Contrato do deck. Fase 0 aberta em 2026-12-14, a partir de uma cópia do deck
> recebido de presente (`decks/sephiroth/`, que fica intacto como referência).
> Se a musa mudar, a mudança é **registrada no histórico**, nunca sobrescrita.

**Identidade de cor:** mono-preto (B)
**Bracket-alvo:** a definir (Portão 1)
**Turno-alvo de vitória:** a definir (Portão 1)
**Papel do comandante:** **payoff**

## A musa

**Supernova repetida.** O Sephiroth drena a cada morte e, na 4ª resolução no
turno, transforma e dá um emblema permanente ("Whenever a creature dies, target
opponent loses 1 life and you gain 1 life"). A face de trás não volta, então o
deck **mata o Sephiroth e traz ele de volta** para transformar de novo e
acumular emblemas. Emblemas se somam e não são removíveis. The Masamune dobra os
gatilhos do Sephiroth e de todos os emblemas (transforma com 2 mortes).

Verificado nos rulings do Scryfall (2026-12-14): emblemas são objetos
independentes; ficha-cópia de DFC é DFC e transforma; cópia de face de trás
entra transformada e **não** gera emblema; Masamune afeta "emblems you own".
Inferência não verificada: o Sephiroth que volta é objeto novo, a contagem de
"quarta resolução" recomeça.

Verificado nas Comprehensive Rules (20261106), regra 903.9a: o comandante que
morre **vai para o cemitério**, e o dono *pode* movê-lo para a zona de comando
como ação baseada em estado. Ou seja, dá para deixá-lo no cemitério para o
RETORNO, e gatilhos de "dies" já disparam antes da escolha.

## Plano em uma frase

Criaturas descartáveis morrem (FORRAGEM) por outlets (SACRIFICIO); cada morte
drena e gera recurso (DRENO, MORTE_VALOR); o Sephiroth morre e volta barato
(RETORNO) para empilhar emblemas até a mesa não aguentar o dreno.

## Eixos

| id | papel | janela | o que faz |
|---|---|---|---|
| FORRAGEM | enabler | early | criaturas e fichas para morrer, incluindo as que voltam sozinhas |
| SACRIFICIO | enabler | early | sacrificar criaturas suas: outlets repetiveis (nucleo: Seer, altares, Tower, Soultrader, Bontu, Yahenni, Erebos, Carrion Feeder) e efeitos unicos (Diabolic Intent, Culling, Zodiark, Gaius, Stir Up Trouble, Deadly Dispute) |
| DRENO | payoff | mid | morte vira perda de vida |
| MORTE_VALOR | payoff | mid | morte vira carta ou mana |
| RETORNO | enabler | mid | trazer o Sephiroth de volta (reanimar, voltar para a mão, morte→cópia); serve também a Gray Merchant, Kokusho, Grave Titan |

Enhancer avulso, sem eixo: The Masamune.

## Estado de mesa vitorioso

A definir no Portão 1 (turno, finishers nomeadas).

## Histórico da musa

- 2026-12-14 — versão criada a partir do deck de presente. Eixo RETORNO
  adicionado (formato "amplo": reanimar + voltar para a mão + morte→cópia).
  As 4 recursões que estavam em FORRAGEM (Reanimate, Phyrexian Reclamation,
  Volrath's Stronghold, Takenuma) migraram para RETORNO.
- 2026-12-14 — SACRIFICIO redefinido: inclui sacrificio de efeito unico, nao so
  outlet repetivel (ja era assim na pratica com Zodiark/Diabolic Intent/Culling).
  Os outlets repetiveis sao o nucleo e sao acompanhados a parte (minimo ~8),
  porque sao eles que fazem 4 mortes no turno e o loop do Plunderer.
