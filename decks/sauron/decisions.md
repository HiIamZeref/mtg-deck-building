# Log de decisões — Sauron, the Dark Lord

## 2026-08-11 — reconstrução do deck e primeira calibração completa

**Contexto:** o `decks/sauron/` descrito no handoff não existia no disco — `git
init` tinha rodado mas nenhum commit, e não havia nada a recuperar (os 17
dangling blobs eram só os arquivos da skill). A lista de 63 + comandante foi
fornecida de novo pelo Felipe e reimportada. As 64 entradas originais foram
preenchidas com oracle text via `card.py --fill`, o que **liquidou a dívida de
verificação herdada** das 9 cartas que estavam na lista. As 3 cartas que a
sessão anterior cortou por presunção de raridade seguem perdidas — os nomes
delas morreram junto com o `decisions.md` antigo.

**Mudanças:**

| Saiu | Entrou | Categoria | Motivo |
|---|---|---|---|
| Along the Crooked Way | Arcane Signet | Ramp | o amass exige criatura *saindo* do cemitério; o deck tem 2 efeitos assim. Menace redundante com Warg Rider |
| Rhovanion Rampager | Dimir Signet | Ramp | os counters vão no Lobo, não no Army — engorda o corpo errado |
| Dark Ritual | Rakdos Signet | Ramp | ritual de uso único não conta em Ramp (proportions.md §3) e `{B}{B}{B}` não paga custos UBR |
| Moria Scavenger | Sauron's Ransom | Card Advantage | loot 1-por-1 é Velocity, não CA (§4). A Ransom fecha CA **e** leva RING ENGINE a 8 |
| Bilbo, Luckwearer | Arguel's Blood Fast | Card Advantage | draw-then-discard é Velocity (§4) |
| Gathering of Darkness | Gravitic Punch | Plan Card / FINISHER | 4 manas, pontual, e a reanimação enfraqueceu com 3 criaturas a menos. A Punch é Fling que **não sacrifica** o Army, com jump-start |
| Gandalf, Friend of the Shire | One Ring to Rule Them All | Mass Disruption | corte de flavor (Princípio 5): Gandalf ajudando Sauron é dissonante. O One Ring paga a categoria MD **e** o eixo RING ENGINE |
| Rage into the Valley | Without Weakness | Plan Card / PROTECAO | o amass pontual mais fraco; slot convertido para tirar PROTEÇÃO da Armadilha das 4 cópias |
| — | 36 terrenos | Land | base de mana montada do zero; ver abaixo |

**Decisões sem mudança de lista:**

- **Blasphemous Act e Toxic Deluge ficam**, apesar de matarem o próprio Army.
  Diagnóstico inicial de anti-sinergia estava errado: Fall of Cair Andros amassa
  X para cada excess noncombat damage, então o wipe recria um Army maior. O wipe
  é combustível, não risco.
- **Warg Rider e Corsairs of Umbar re-rotuladas** de AMASS ENGINE para ARMY
  BUFFER e FINISHER. Regra invocada: §7, *"aloque-a onde o eixo está mais
  carente"*. Amass tinha 13 fontes; evasão tinha 2, e conexão repetível tinha 1.
- **Misty Mountains Raider mantida** apesar de ser o amass mais caro do deck
  (5 manas, sem evasão nem buff). Motivo declarado pelo Felipe: já possui a
  carta física.
- **Reliquary Tower mantida por ora**, mas é redundante com Thought Vessel (as
  duas dão "no maximum hand size") e produz só `{C}` num deck apertado de
  fontes. Trocá-la por um dual UB/UR levaria o azul de 18 para 19 fontes.
- **Electropotence rejeitada** na busca de FINISHER: o gatilho é *"whenever a
  creature you control **enters**"*, e o token de Army entra uma vez só — a
  partir do T3 é carta morta.
- **Rhystic Study rejeitada** em favor de Arguel's Blood Fast, por escolha do
  Felipe. Seria o 2º game changer de 3 permitidos no Bracket 3.

**Base de mana (36 terrenos novos, 38 no total):**

Faixa escolhida: pain + check + slow lands (o tier de Bracket 2–3 do
`mana-base.md`), 3 por par de cor, mais Command Tower / Crumbling Necropolis /
Xander's Lounge / Path of Ancestry para as três cores, e 15 básicos (6 Swamp,
5 Mountain, 4 Island). Três terrenos entraram por flavor **e** função:
Goblin-town (põe counters direto no Army), Mount Doom e Great Hall of the
Citadel (dois manas de qualquer cor, só para mágicas lendárias — fixing
dedicado ao comandante de `{3}{U}{B}{R}` e às 6 outras lendárias).

**Teste de viabilidade dos eixos (`scan.py --viabilidade`, primeira execução):**

| Eixo | Pool | Veredito |
|---|---|---|
| AMASS ENGINE | 20 | viável (pede 8) |
| RING ENGINE | 33 | viável (pede 8) — confirma que era eixo, não sub-tema |
| PROTECAO DO ARMY | 143 | viável (pede 6) |
| FINISHER | 128 | viável (pede 6) |
| ARMY BUFFER | **7** | marginal vs 8 |

**ARMY BUFFER em 6/8 é teto de pool, não lacuna.** O pool inteiro de Grixis tem
7 cartas que buffam Armies/Orcs/Goblins coletivamente e o deck roda 6 delas.
Desvio consciente com gatilho legítimo (Princípio 9) — **não tentar "corrigir"
esse −2 em revisões futuras**; não há carta para preencher.

**Em aberto:**

- Azul em 18/38 fontes (47%), abaixo do piso de 50% do `mana-base.md`. Desvio
  consciente: azul é a cor mais leve (18 pips contra 32 do preto). A troca de
  Reliquary Tower por um dual resolve.
- ARMY BUFFER 6/8, FINISHER 5/6, PROTEÇÃO 4/6 — todos dentro da tolerância ±2,
  mas PROTEÇÃO segue no limite da Armadilha das 4 cópias. Atenuante que o
  validador não enxerga: os 6 counterspells protegem o Army de fato, e a §3 os
  classifica em Targeted Disruption.
- Card Advantage em 9/12: preço assumido do corte do Gandalf.
- `scan.py --viabilidade` ainda não rodado contra as queries dos 5 eixos.
