# Musa — Cosmic Spider-Man (Aranhaverso)

> Reconstruída no WORKFLOW B (deck já existente), a partir da lista anotada pelo
> Felipe em 2026-08-26. Este arquivo é o contrato do deck.

**Identidade de cor:** WUBRG (5 cores)
**Bracket-alvo:** 3 (a confirmar)
**Turno-alvo de vitória:** T7 (a confirmar)
**Modo usado:** Template Completo (A) — deck pronto, em revisão

## Restrição de flavor (regra dura, acima da otimização)

Toda carta precisa ser de uma destas origens:

| Código | Set |
|---|---|
| `spm` / `spe` / `pspm` | Marvel's Spider-Man (+ Eternal, promos) |
| `mar` | Marvel Universe (masterpiece — ex. *Master Weaver, Web Protector* = Arasta) |
| `msh` / `msc` | Marvel Super Heroes (+ Commander) |
| `sld` | Secret Lair com arte Marvel (ex. *Earth's Mightiest Emblem* = Arcane Signet) |

**Consequência metodológica:** o Princípio 7 (evitar repetir staples) cede para a
restrição de flavor. O pool é fechado — se a única Fellwar Stone legal é a de
`msc`, ela repete e pronto.

**Divergência conhecida:** as 8 terras "Town" de Final Fantasy (Baron, Gohn,
Gongaga, Insomnia, Sharlayan, Treno, Vector, Windurst) violam a regra acima.
Status: a confirmar se são placeholders.

## Estado de mesa vitorioso

Cosmic Spider-Man em campo a partir do T5–6. No início do combate ele dá
**voar + first strike + trample + lifelink + haste** a *todas as outras Aranhas*.
O turno vencedor é um board de 4–6 Aranhas — legends e cópias delas — atacando
por cima com trample e lifelink, com o dano cavando mais cartas via os gatilhos
de "combat damage" (SP//dr, Symbiote Spider-Man, Impostor Syndrome).

**Linha concreta:** Spider-Verse em campo (legend rule desligada para Aranhas) →
Rite of Replication kickado numa Aranha lendária grande = **5 cópias legais**.
Cosmic Spider-Man dá voar/trample/lifelink/haste a todas no início do combate.

**Linha de valor:** Impostor Syndrome + Spider-Verse — cada Aranha nontoken que
conecta cria uma cópia não-lendária dela. O board dobra a cada combate.

## Os eixos (revisados — a lista original tinha 11 rótulos)

| # | Eixo | Janela | O que faz | Query |
|---|---|---|---|---|
| 1 | **Spider Legend** | mid | corpo com tipo Spider, que o comandante buffa | `(set:spm or set:msc or set:msh or set:mar) t:spider` |
| 2 | **Replicação** | mid | copiar Aranhas e habilidades; Spider-Verse desliga o legend rule | `... (o:/token that's a copy/ or o:/copy of target/)` |
| 3 | **Impulso / jogar de fora da mão** | mid | liga Spider-Verse e Spider-Man 2099 ("cast a spell from anywhere other than your hand") | `... o:/exile the top card of your library. You may play/` |
| 4 | **Proteção do board largo** | mid | o plano é go-wide; um wipe adversário é a derrota. **Fechado em 8 cópias (2026-08-26)** | `... (o:/phase out/ or o:/gain indestructible/ or o:/gain hexproof/)` |
| 5 | **Interação** | early | TD + MD; segurar a mesa até o T5–6 | — |

## Sub-rótulos de Finisher (obrigatório ≥2–3)

1. **Multiplicação de Aranha** — Rite of Replication kickado, Impostor Syndrome,
   Helm of the Host (candidato), sob Spider-Verse.
2. **Combate extra** — Relentless Assault (hoje 1 cópia só — armadilha das 4).
3. **Alfa com evasão total** — o próprio gatilho do comandante: voar + trample +
   first strike numa mesa de blockers terrestres.

## Problema estrutural do comandante

Cosmic Spider-Man é **Enhancer puro**: ele não gera board nem cartas, só
multiplica o que já está lá. MV 5 em WUBRG, sem proteção própria. Três
consequências diretas:

1. **Multiplicar zero.** Sem Aranhas em campo, ele é um 4/4 solitário. O deck
   precisa de muitos Enablers baratos (Aranhas de 1–3 manas), não de mais
   Enhancers.
2. **Base de mana é o gargalo real**, não a lista de feitiços. WUBRG no T5.
3. **Ele não compra cartas.** Todo o Card Advantage tem que vir de outro lugar —
   e hoje não vem de lugar nenhum (2 cartas na categoria).

## Histórico da musa

- **2026-08-26** — musa reconstruída a partir da lista existente. Achado
  principal: o Felipe descreveu o deck como "colocar várias aranhas no campo",
  mas o pool inteiro de Marvel só tem **6 cartas que criam tokens de Spider**.
  A largura do deck não vem de tokens — vem de **cópias de Aranhas lendárias**
  sob Spider-Verse. O eixo "Token Generation" morre e é absorvido por
  **Replicação**. *Parallel Lives* fica sem enablers (4 no deck inteiro).

## Inventário de proteção do pool Marvel (varredura de 2026-08-26)

A coleção inteira (spm/spe/pspm/mar/msh/msc) tem **exatamente 4 efeitos de
proteção em massa**. Não existe um quinto — a busca é definitiva, não precisa
ser refeita:

| Carta | Custo | Set | Situação |
|---|---|---|---|
| Heroic Intervention | `{1}{G}` | sld | no deck desde o início |
| Clever Concealment | `{2}{W}{W}` | msc | **entrou** — convoke; phase out escapa de exílio e sacrifício |
| Invisible Force Field | `{1}{W}` | msc | **entrou** — rebound, dois turnos por carta |
| T'Challa's Protection | `{2}{W}` | mar | **recusada** — é Teferi's Protection (game changer); Felipe optou por manter o deck em 0 GC |

De alvo único, o que sobrou de relevante: Spectacular Spider-Man (sac, time
todo), Spider-Man To the Rescue (flash + Spider), Spectacular Tactics (modal),
Lightning Greaves, Hide on the Ceiling.

Descartados com motivo, para não voltarem à mesa: **Silkguard** (só protege
criaturas *modified*, e o deck tem poucos counters/equipamentos), **Iconic
Shield** (equip {3}, só funciona em combate), **Secret Identity** (transforma a
criatura em Citizen 1/1 — remove o tipo Spider justamente no turno em que o
comandante importa), **Dora Milaje Elite** (funciona — quase todo o board é
lendário — mas flavor Pantera Negra e a 9ª cópia era supérflua), **Patriot,
Shield Wielder** e **Foggy Nelson** (corpos genéricos, não-Aranha).

## Sinergia registrada: riot é o que faz o eixo Copy fechar

`Spider-Punk` dá riot às outras Aranhas. Sob `Spider-Verse` (legend rule
desligado), um `Rite of Replication` kickado cria 5 cópias que **entram com
haste e atacam no mesmo turno**. Sem riot, as 5 cópias ficam paradas um turno
inteiro esperando o wipe adversário — o eixo Copy vira valor sem teto.

Custo aceito conscientemente: enquanto Spider-Punk está em campo, "spells and
abilities can't be countered" desliga os 5 counterspells do deck e "damage can't
be prevented" desliga Arachnogenesis e Comeuppance. Proposto para corte na
sessão 3 e **mantido por decisão do Felipe** — não repropor.

## Sinergia registrada: web-slinging + To the Rescue

`Spider-Man, To the Rescue` se vira sozinho no ETB ("you may tap him"), sem
atacar. Fica tapped em campo e vira alvo natural do web-slinging de
`Spider-Sense` `{U}`, `Scarlet Spider` `{R}{G}`, `Silk` e `Spider-Man India`:
desconta a mágica devolvendo ele à mão, e o flash o recoloca em campo para outro
indestrutível.
