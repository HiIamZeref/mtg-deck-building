# Musa — Y'shtola, Night's Blessed

> Contrato do deck. Todo passo é conferido contra este arquivo. Se a musa mudar,
> a mudança é **registrada no histórico**, nunca sobrescrita.

**Identidade de cor:** Esper — WUB
**Bracket-alvo:** 3 (Upgraded) — 1 game changer (Bolas's Citadel) de um teto de 3.
Restrição declarada pelo Felipe: **sem tutores rápidos nem game changers "absurdos"**.
**Turno-alvo de vitória:** T8 *(a confirmar com o Felipe)*
**Modo usado:** Template Completo (A) — Workflow B (deck existente)

## Estado de mesa vitorioso

T8: Y'shtola em campo com **2–3 cópias não-lendárias dela** ao lado. Um único
feitiço não-criatura de MV ≥ 3 dispara 3–4 vezes: **6–8 de dano em cada oponente
e 6–8 de vida para mim**, de uma vez. Dois feitiços grandes no mesmo turno
fecham a mesa. Os encantamentos de prisão (Propaganda, Ghostly Prison, Norn's
Annex) seguram o combate enquanto o dreno acumula.

**As três finishers declaradas** (`finisher: true`): **Debt to the Deathless** e
**Exsanguinate** (X-drenos que convertem a mana acumulada em vida perdida) e
**Bolas's Citadel** — que fecha por duas vias: encadear a biblioteca do topo
pagando vida (a Y'shtola devolve 2 de vida por gatilho, refinanciando o encadeamento)
ou sacrificar dez não-terrenos para 10 de dano em cada oponente.

Não é um plano de combate. É **um motor de dreno simétrico que escala pelo
número de corpos idênticos**, protegido por uma parede de taxação.

## Problema estrutural do comandante

Y'shtola tem **duas travas** que a lista atual não resolve:

1. **A trava do gatilho.** Ela só pinga com *noncreature spell com mana value 3
   ou maior*. Todo o pacote barato do deck — Sol Ring, os 3 Talismans, Arcane
   Signet, Fellwar Stone, Thought Vessel, Swords to Plowshares, Curiosity,
   Mystic Remora — é **invisível** para ela. Hoje 28 das 62 mágicas ligam o
   gatilho.
2. **A trava da lenda.** Ela é **Legendary**. Copiar a carta pura faz a legend
   rule matar uma das duas. A musa "várias Y'shtolas no campo" é
   **mecanicamente impossível** sem uma de três saídas.

A estratégia subverte isso em três frentes:

1. **As três saídas da legend rule.** (a) cópias que dizem *"except it isn't
   legendary"* (Multiversal Recruitment, Quantum Misalignment, Spark Double);
   (b) cópias que **renomeiam** (Chameleon, Master of Disguise; Impossible Man;
   Taskmaster, Mercenary Mimic); (c) **quebradores da regra** — Council of Reeds
   e Sakashima of a Thousand Faces desligam a legend rule inteira e liberam
   qualquer clone genérico.
2. **Redundância pelo efeito, não pela carta.** Papalymo Totolymo e os tokens de
   Wizard (Cornered by Black Mages, Transpose, Circle of Power) têm a *mesma* habilidade da Y'shtola **sem a restrição de MV ≥ 3**.
   São a versão barata e cedo do mesmo eixo.
3. **Cost Reducer é aliado do gatilho, não concorrente.** Redução de custo mexe
   no *total cost*, não no *mana cost* — logo **não muda o mana value**. Um
   feitiço MV 5 reduzido para {2} continua MV 5 e continua pingando. Reducers
   permitem **dois ou três gatilhos por turno** em vez de um.

## Orçamento de mana da win con

- Peças: Y'shtola (4) + um habilitador de cópia, ex. Council of Reeds (3) +
  uma cópia, ex. Multiversal Recruitment (4) + um feitiço MV ≥ 3 de dreno,
  ex. Debt to the Deathless (X=4 → 8)
- **Total: 19 manas**
- Teto do Bracket 3: **35**
- Cabe? **Sim, com folga.** O gargalo era **densidade de cópias** — resolvido na
  revisão 1: o eixo saiu de 0 cartas reais para 10.

## Eixos

*(estrutura-alvo — 5 eixos, dentro do máximo do Princípio 6)*

- id: **MULTIPLICACAO DE PINGUE** | papel: enhancer | janela: mid — **11/8 ✅**
  `id<=wub f:commander ((o:"isn't legendary" or o:"except his name is" or o:"except it's not legendary") o:copy) or (o:"you cast a noncreature spell" o:"each opponent")`
- id: **VIDA -> DRENO** | papel: payoff | janela: mid — **8/8 ✅**
  `id<=wub f:commander o:"whenever you gain life" o:"loses"`
- id: **PRISAO E TAXA** | papel: enabler | janela: mid — **7/8** (alvo declarado 7)
  `id<=wub f:commander (o:"whenever an opponent casts" or o:"unless its controller pays")`
- id: **COST REDUCER** | papel: enabler | janela: late — **5/6 ⚠️**
  `id<=wub f:commander (o:"spells you cast cost" or o:"second spell you cast each turn" or o:"untap up to three lands")`
- id: **PROTECAO** | papel: enabler | janela: late — **3/6 ⚠️**
  `id<=wub f:commander (o:"hexproof" or o:"indestructible" or o:"protection") cmc<=3`

**Recursão é CRITÉRIO transversal, não eixo.** Não tem orçamento de slots: em
empate entre duas cartas para um slot de Card Advantage, Mass Disruption ou
Targeted Disruption, ganha a que tem flashback/rebound **e MV ≥ 3** — porque
custo alternativo não muda mana value, então ela liga a Y'shtola **duas vezes**.

## Teste das 3 Perguntas, ancorado neste deck

1. **Gera a condição de vitória?** → põe mais um corpo que pinga em campo, ou é
   um feitiço não-criatura de **MV ≥ 3** que dispara os pingues, ou protege os
   corpos que pingam.
2. **Cava para achar a condição?** → compra líquida. Atenção: a compra da
   Y'shtola (*end step, se um jogador perdeu 4+ de vida*) **liga sozinha** a
   partir de 2 cópias — o dreno é o motor de compra.
3. **Impede os oponentes de vencerem antes?** → remoção pontual, counter, ou
   taxação/prisão que atrase o combate deles enquanto o dreno acumula.

## Fatos de regra que o deck depende (verificados no oracle / CR)

- **O gatilho da Y'shtola exige `noncreature spell with mana value 3 or
  greater`.** Feitiços de X contam o X escolhido enquanto estão na pilha —
  Exsanguinate/Torment of Hailfire com X ≥ 1 **ligam**.
- **Redução de custo NÃO muda mana value.** Mana value vem do *mana cost*
  (CR 202.3); reduções entram no *total cost*, calculado à parte (CR 601.2f).
- **Copiar um feitiço não é conjurar um feitiço.** Storm of Saruman e afins
  colocam a cópia na pilha sem "cast" — **não** disparam a Y'shtola nem os
  tokens de Wizard. Copiar *permanentes* é o eixo; copiar *feitiços* não é.
- **Cópia da comandante não é a comandante.** Um Spark Double copiando a
  Y'shtola vai para o cemitério ao morrer — não há substituição para a Zona de
  Comando, e não paga imposto de comandante.
- **Council of Reeds** e **Sakashima of a Thousand Faces** desligam a legend
  rule (criaturas / permanentes que você controla). Com um deles em campo,
  clones genéricos (Clone, Cackling Counterpart, Mirror Image) passam a valer.
- **Y'shtola é 2/4 com vigilance** — relevante para cópias condicionadas a dano
  de combate (Impostor Syndrome), que são frágeis aqui.

## Histórico da musa

- **2026-08-12 — musa reescrita: "Y'SHTOLA COPY" promovido a eixo central.**
  Estava declarado como desejo mas tinha **0 cartas reais** na lista (Papalymo e
  Queza foram rotulados "Yshtola Copy" pelo Felipe, mas são pingers
  independentes, não cópias). O set Marvel Super Heroes (MSH/MSC, 26/06/2026)
  trouxe o pool que faltava.
- **2026-08-12 — "Pinger" NÃO morre; é absorvido.** A leitura inicial do Felipe
  era cortá-lo. Diagnóstico contrário: Papalymo e os tokens de Wizard são o
  **mesmo efeito da Y'shtola sem a trava de MV ≥ 3**, ou seja, a redundância
  funcional barata do eixo de cópia. Fundidos em MULTIPLICACAO DE PINGUE.
- **2026-08-12 — "Stax" e "Spell Punish" fundidos em PRISAO E TAXA.** Tinham 4 e
  3 cópias separados (Armadilha das 4 cópias nos dois); juntos passam do limiar.
