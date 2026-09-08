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

**As três finishers declaradas** (`finisher: true`): **Cloud, Ex-SOLDIER** (21 de
dano de comandante em dois combates), **Tifa, Martial Artist** (é ela que abre o
segundo combate) e **Vincent, Vengeful Atoner** (replica o dano em cada outro
oponente com poder ≥ 7). A lista anterior nomeava Genji Glove e Aurelia, que
saíram na revisão 2 — o contrato estava desatualizado.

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

*(5 eixos, dentro do máximo do Princípio 6 — reescritos em 08/09; a estrutura
antiga está no histórico, no fim deste arquivo)*

A cadeia causal do deck, e cada elo é um eixo:

```
FERRARIA (enabler)   ->  equipar e conjurar equipamento fica barato
      v
ARSENAL (enabler)    ->  o atacante fica grande e ganha efeitos roubados
      v
EVASAO (enabler)     ->  o dano passa pelo bloqueio
      v
ATACANTES (payoff)   ->  conectar vira dano, valor, tesouro, combate extra
      v
ATAQUES ADICIONAIS (enhancer)  ->  multiplica as conexoes
```

- id: **FERRARIA** | papel: enabler | janela: early — **14/12 ✅**
  `id<=rgw (o:"Equipment spells you cast cost" or o:"equip abilities you activate cost" or o:"search your library for an Equipment" or o:"equip {0}" or o:"attach") -t:land`
- id: **ARSENAL** | papel: enabler | janela: early — **16/12 ✅**
  `id<=rgw t:equipment`
- id: **ATACANTES** | papel: payoff | janela: mid — **7/8**
  `id<=rgw t:creature (o:"whenever this creature attacks" or o:"whenever you attack" or o:"deals combat damage to a player")`
- id: **ATAQUES ADICIONAIS** | papel: enhancer | janela: mid — **7/8**
  `id<=rgw (o:"additional combat phase" or o:"double strike") -t:land`
- id: **EVASAO** | papel: enabler | janela: mid — **5/8 ⚠️**
  `id<=rgw (o:"creatures you control have trample" or o:"have vigilance and trample" or o:"can't be blocked") -t:land`

### Dois CRITÉRIOS transversais — não são eixos, não têm orçamento de slots

**LIMIAR 7.** Cruzar poder 7 não é recurso escasso: é propriedade emergente de
equipar duas coisas. Medido em 08/09, num board típico de T6 — **dois
equipamentos quaisquer cruzam 7 em 91% das combinações no Cloud/Tifa (base 4/4)
e 82% no Vincent/Lightning/Akiri/Kutzil (base 3/3)**; com três, 99% e 97%. Todo
par que falha no Cloud contém Darksteel Plate ou Lightning Greaves, as duas
únicas peças com zero de poder. Quem garante o limiar é a **FERRARIA**, não uma
contagem própria.
*Uso como critério:* em empate entre dois equipamentos para um slot, ganha o que
contribui mais para cruzar 7 **em combinação** — nunca "cruza sozinho".

**BLINDAGEM.** Manter a ameaça viva é função real, mas as 6 cartas que a fazem
já são contadas em `categoria`: Clever Concealment e Ultimate Magic: Holy são
`Mass Disruption`; Darksteel Plate, Lightning Greaves e Sword of Wealth and Power
são ARSENAL; Akiri é `Card Advantage`. Um eixo aqui contaria o mesmo trabalho
duas vezes.
*Uso como critério:* entre dois equipamentos de buff equivalente, ganha o que
também protege.

> ⚠️ **Blindagem não é evasão.** Confirmado nas rulings em 08/09: permanente com
> phase out *"can't attack or block"*, e criatura que atacava e sai de fase é
> **removida do combate**. Clever Concealment nunca ajuda a conectar.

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

- **2026-09-08 — migração para schema 4 e reescrita dos eixos.** A estrutura
  antiga (LIMIAR 7 / CADEIA DE COMBATE / FERRARIA / CONECTAR) foi substituída
  pela cadeia causal de 5 elos acima. Duas mortes e um nascimento:
  - **LIMIAR 7 morreu como eixo** (era 17 cópias, o dobro da régua, e não
    aceitava um `papel` porque continha enablers *e* payoffs). Virou critério
    transversal, com a matemática acima. O Felipe já tinha derrubado a premissa
    "o equipamento precisa cruzar 7 sozinho" na revisão 2; ela voltou disfarçada
    de contagem e foi derrubada de novo, agora com número.
  - **CONECTAR morreu como eixo** (12 cópias) porque eram **duas coisas
    coladas**: blindagem (6 cartas, todas já contadas em `categoria`) e evasão.
    Revisão carta a carta feita pelo Felipe; o achado veio dela.
  - **EVASÃO nasceu com 5/8** — Red XIII, Garruk's Uprising, Behemoth Sledge,
    Sword of Feast and Famine, Wrecking Ball Arm. Só contam as que concedem a
    **outra** criatura: Vincent (menace), Lightning e Danitha New Benalia's
    (trample) trazem a sua e não ajudam o comandante a conectar.
    **É a maior lacuna do deck**, e estava invisível dentro do CONECTAR de 12.
    Ironia registrada: **Colossus Hammer, o enabler de limiar mais icônico da
    lista, faz a criatura *perder* flying.**
  - **ARSENAL ressuscitou.** Foi morto em 05/09 por virar balde genérico sob a
    regra de uma-categoria-só — regra que o schema 4 revogou. A sobreposição com
    EVASÃO caiu de 6 cartas para 3 quando CONECTAR foi separado.
