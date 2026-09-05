# Musa — Cloud, Ex-SOLDIER

> Contrato do deck. Escrito na revisão de 2026-09-05, a partir do precon
> "Counter Blitz" (FIN) já com as primeiras mexidas do Felipe.

**Identidade de cor:** Naya — RGW
**Bracket-alvo:** 3 (Upgraded)
**Turno-alvo de vitória:** T6–7
**Modo usado:** Template Completo (A) — deck existente, WORKFLOW B

## A musa: o limiar de poder 7

O precon não é "Voltron genérico". O designer escondeu **um único número** em
seis cartas diferentes, e é ele que amarra o deck:

| Carta | O que acontece com poder ≥ 7 |
|---|---|
| Cloud, Ex-SOLDIER | cria 2 Treasures ao atacar |
| Tifa, Martial Artist | destrava TUDO + fase de combate adicional |
| Vincent, Vengeful Atoner | o dano dele se repete em cada outro oponente |
| Bugenhagen, Wise Elder | compra uma carta por turno |
| Sephiroth, Fallen Hero | coloca cada modificada em base **7/5** (enabler em massa) |
| Wrecking Ball Arm | base **7/7** por {2} (enabler mais barato) |

Equipamento **não é o fim** — é o meio de cruzar 7. Toda carta do deck responde
a uma de duas perguntas: *"isso me leva a 7?"* ou *"isso paga por eu estar em 7?"*

## Estado de mesa vitorioso

T6–7: Cloud em campo com Colossus Hammer / Belt of Giant Strength / Wrecking
Ball Arm anexado (poder ≥ 7), com trample (Garruk's Uprising / Red XIII).
Ataca → Cloud compra 1 por criatura equipada atacando + 2 Treasures.
Conecta → Tifa destrava tudo e abre o **segundo combate**. Nesse segundo
combate, Vincent (também em 7+) replica o dano em cada oponente.
Overpowering Attack por freerunning {2}{R} abre o terceiro.
21 de dano de comandante em dois combates, ou mesa inteira drenada por Vincent.

## Problema estrutural do comandante

Cloud custa **5** e o precon quer equipá-lo com peças de **equip {8}**
(Colossus Hammer) e **equip {7}** (Wrecking Ball Arm). O custo de *anexar* —
não o de conjurar — é a fraqueza real: a lista base tinha só 4 cartas que
reduziam ou driblavam equip, o que na régua de cópias equivale a não ter
nenhuma (Armadilha das 4 cópias).

**A subversão é a FERRARIA:** reduzir, zerar ou driblar o equip, e tutorar o
equipamento certo. Puresteel Paladin (equip {0} com metalcraft), Forge Anew
(primeiro equip do turno grátis + em instant speed), Fighter Class L2, Professor
Hojo, Cid, e Belt of Giant Strength — cujo equip {10} custa X a menos, onde X é
o poder do alvo, ou seja, **fica mais barato exatamente quando você mais precisa**.

## Orçamento de mana da win con

- Peças: Cloud (5) + Colossus Hammer (1) + equip via Puresteel/Forge Anew (0) + Tifa (4)
- Total: **10 manas**
- Teto do Bracket 3: **35**
- Cabe? **Sim, com folga.** Sobra orçamento para blindagem e para o terceiro combate.

## Eixos

- id: LIMIAR 7 | janela: mid | query: `id<=rgw (o:"power 7 or greater" or o:"base power and toughness" or o:"+10/+10" or o:"+7/+7") -t:land`
- id: CADEIA DE COMBATE | janela: mid | query: `id<=rgw o:"additional combat phase" -t:land`
- id: FERRARIA | janela: early | query: `id<=rgw (o:"Equipment spells you cast cost" or o:"equip abilities you activate cost" or o:"search your library for an Equipment" or o:"equip {0}") -t:land`
- id: CONECTAR | janela: mid | query: `id<=rgw (o:"hexproof" or o:"indestructible" or o:"trample" or o:"can't be blocked" or o:"phase out") -t:land cmc<=4`

### Sub-rótulos das 30 Plan Cards

- **Enabler do limiar** — Colossus Hammer, Wrecking Ball Arm, Belt of Giant Strength, Nettlecyst, Sephiroth
- **Ferraria** — Steelshaper's Gift, Stoneforge Mystic, Cloud Midgar Mercenary, Fighter Class, Forge Anew, Cid, Puresteel Paladin, Professor Hojo
- **Finisher (≥2, obrigatório)** — **Vincent, Vengeful Atoner** (dano replicado em cada oponente), **Tifa + Genji Glove** (combate extra = dano de comandante dobrado), **Aurelia, the Warleader**
- **Conectar e sobreviver** — Lightning Greaves, Darksteel Plate, Champion's Helm, Clever Concealment, Bastion Protector, Zack Fair, Trailblazer's Boots, Conqueror's Flail, Red XIII, Garruk's Uprising

## Teste das 3 Perguntas, ancorado neste deck

1. **Gera a condição de vitória?** → leva uma criatura a poder ≥7, dá um combate
   adicional, ou faz o dano passar (trample/evasão).
2. **Cava para achar a condição?** → tutora Equipment, ou compra ao conectar.
3. **Impede os oponentes de vencerem antes?** → remoção pontual, wipe, ou
   proteção da ameaça equipada (que é o recurso mais frágil do deck).

## Histórico da musa

- 2026-09-05 — versão inicial. Musa identificada como **limiar de poder 7**, não
  "Voltron". Eixo `ARSENAL` (o pacote de equipamento em si) foi criado e
  **morto no mesmo dia**: virou balde genérico e a regra de uma-categoria-só
  fazia os equipamentos serem contados em LIMIAR 7 e CONECTAR, deixando ARSENAL
  com 5 cópias artificiais. Dissolvido nesses dois eixos. Equipamento é o
  substrato do deck, não um eixo.
- 2026-09-05 — decidido com o Felipe: **Cloud é o comandante**, Tifa fica nas 99
  (não são partners; o precon de FIN traz duas faces e escolhe-se uma).
- 2026-09-05 (revisão 2) — premissa minha derrubada pelo Felipe: **equipamento não
  precisa cruzar 7 sozinho**. Com FERRARIA em 11 cartas, empilhar 2–3 equipamentos
  é a linha normal, então o critério de entrada de um EQ é valor total agregado,
  não "cruza o limiar isolado". Machinist's Arsenal, Summoning Materia, Behemoth
  Sledge e Hero's Blade voltaram por causa disso.
- 2026-09-05 (revisão 2) — **CADEIA DE COMBATE reduzida de 8 para 5** por decisão
  do Felipe, para abrir slots. Genji Glove e Aurelia saíram (topo da curva).
  Se o eixo ficar fraco na mesa, o banco é Karlach, Full Throttle e Savage Beating.
