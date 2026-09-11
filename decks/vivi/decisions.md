# Decisões — Vivi Ornitier

## 2026-09-10 — Fase 0, portões 1 e 2, bloco Card Advantage

### Origem

O Felipe já tinha um deck de **ping** com o Vivi (Fated Firepower + dobradores
de dano vermelho). Ele concluiu que **Kuja, Genome Sorcerer** serve melhor àquele
plano e decidiu reaproveitar o Vivi para **spellslinger/storm**. O pool desta
sessão é a soma das cartas do deck de ping com as cartas novas: 85 entradas,
gravadas em `pool.yaml` e preenchidas pelo Scryfall.

### Portão 1 — o contrato

Aprovado com três achados mecânicos que mexeram no esboço original.

1. **Vivi é 0/3 e a mana é um saque, não uma torneira.** Uma ativação por turno,
   só no seu turno. Isso obriga o deck a carregar mana de fora do Vivi para
   conjurar as mágicas que o engordam *antes* do saque.
2. **Storm não alimenta o Vivi.** Cópia não é conjurada. Thousand-Year Storm,
   Prismari, Bonus Round, Narset's Reversal e o keyword Storm não põem contador,
   não dão o ping e não somam na contagem de storm das mágicas seguintes. O eixo
   de storm foi reclassificado de enabler para **enhancer**.
3. **O cemitério alimenta.** Past in Flames, Lier e o modo flashback do Will of
   the Jeskai fazem você *conjurar* de novo. Esse pacote assumiu o papel de
   enabler que o storm parecia ter.

Decidido pelo Felipe: **wincon primária é feitiço de X**, ping como amaciador.
Turno-alvo **T7**, Bracket **3**, sem teto de orçamento em dinheiro.

**Ruling conferido em 10/09** (rulings oficiais do Mizzix's Mastery): conjurar
"sem pagar o custo de mana" obriga **X = 0**. Consequência registrada: Mizzix's
Mastery, Arcane Bombardment e Omniscience **não recuperam feitiço de X**. Já
cópia de feitiço de X **mantém o X do original**, então o pacote de cópia é o
multiplicador da wincon.

### Identificação de cartas

Quatro nomes da lista do Felipe não existiam no Scryfall. Resolvidos:

| Nome dado | Carta real |
|---|---|
| Endwalker | Brainstorm |
| Kushala Daora's Fury | Snap |
| Thrum of the Vestige | **Lightning Bolt** (print FCA, Final Fantasy: Through the Ages) |
| Hope's Aero Magic | **Cyclonic Rift** (print Secret Lair) — **game changer** |

Nota de sabor: existe um print de Lightning Bolt chamado **Vivi's Thunder Magic**.

### Portão 2 — os eixos

Seis eixos, no teto do Princípio 6. Viabilidade rodada em 10/09: todos passam
com folga grande no Scryfall (o menor é DETONACAO com 80 candidatos para régua
de 6).

Duas fronteiras declaradas para a matriz de sobreposição não inflar:
COMBUSTIVEL exige que a mágica **se pague**; BLINDAGEM **não inclui
counterspell**, que é Targeted Disruption por categoria.

**Ajuste em 10/09:** a query do COMBUSTIVEL foi de `mv<=2` para `mv<=3`. O censo
expôs a inconsistência: Frantic Search e Combat Tutorial são mv 3, se pagam com
folga e já estavam sendo contadas no eixo. O critério real sempre foi "barata e
se paga", não o número 2.

### Censo do pool (antes de qualquer corte)

| Categoria | Principal | Efetiva | Ref CZ |
|---|---|---|---|
| Land | 30 | 30 | 38 |
| Ramp | 5 | 5 | 10 |
| Card Advantage | 10 | 10 | 12 |
| Targeted Disruption | 17 | 17 | 12 |
| Mass Disruption | 2 | 3 | 6 |
| Plan Card | 36 | 43 | 30 |

**Diagnóstico:** o pool é um deck **oito terrenos e cinco rampas curto**, que
paga a conta com treze Plan Cards e cinco remoções a mais. A aritmética do
conserto fecha quase exata: entram 13, sai 1 de excesso, e há 18 cortes
disponíveis no excedente.

### Bracket

Registro do fato, para não se perder: **Niv-Mizzet, Parun + Niv-Mizzet,
Visionary são um infinito de duas peças por 12 manas** — Parun pinga a cada
compra, Visionary compra a cada dano não-combate. Ophidian Eye sobre o Parun é o
mesmo infinito por 9. **Tandem Lookout e Ophidian Eye são ambas mv 3**, logo o
mesmo custo; a única assimetria é o flash da Ophidian Eye, que a torna a mais
rápida das duas. O Felipe optou por cortar Tandem Lookout e Curiosity e manter
Ophidian Eye e os dois dragões. Decisão mantida após o esclarecimento.

Game changers no deck até aqui: nenhum. No pool: Mystical Tutor e Cyclonic Rift
(teto do Bracket 3 é 3).

### Bloco Card Advantage — alvo 12, fechado em 11

Método combinado com o Felipe: preencher primeiro as categorias-base e checar o
double-duty contra os eixos, trazendo candidatas do Scryfall e do EDHREC além do
pool.

Entraram do pool: Archmage Emeritus, Niv-Mizzet Visionary, Niv-Mizzet Parun,
Ophidian Eye, Will of the Jeskai, Mystic Remora, Combat Tutorial.

Entraram de fora: **Firemind's Research** (CA + DETONACAO), **Case of the
Ransacked Lab** (CA + redutor de custo), **Sea Gate Restoration** (MDFC: Land +
CA), **Chemister's Insight** (CA + RECAST).

Recusadas nesta rodada, sem prejuízo: Expressive Iteration, Big Score, Midnight
Clock, Echo of Eons, Valakut Awakening, Archmage of Runes, Wheel of Fortune,
Windfall. Todas verificadas e disponíveis se uma vaga abrir.

**Pendências do bloco:** a 12ª vaga segue aberta; Sea Gate Restoration está
marcada pelo Felipe como corte provável por mv 7; Mystic Remora é repetição
(sauron, yshtola) e o Princípio 7 não foi resolvido.


## 2026-09-11 — blocos por categoria e eixo, e o fechamento em 100

Método combinado com o Felipe: encher cada categoria-base e cada eixo até a
régua, checando double-duty, e **cortar no fim**. "É mais fácil cortar pra termos
menos cartas do que faltar no final."

### Correções de rótulo que o Felipe fez

1. **Archmage Emeritus e Case of the Ransacked Lab não são COMBUSTIVEL.** São
   permanentes que *recompensam* conjurar, não mágicas baratas que se pagam. Eu
   tinha misturado payoff com combustível.
2. **O comandante também não é COMBUSTIVEL.** Pela mesma lógica: Vivi é a
   premissa do plano, não membro dele. `eixo: []`, e o validador parou de aplicar
   o desconto de "contém o comandante".
3. **Case of the Ransacked Lab não passou para Ramp.** Redutor de custo não
   adiciona mana, que é a mesma régua que manteve Goblin Electromancer fora da
   cota. Mudar isso subiria Ramp de 7 para 9 sem carta nova entrar.

### Morte do eixo IGNICAO

Ver o histórico do `musa.md`. Resumo: não era motor, era a categoria Ramp com
outro nome. Nenhuma carta saiu por causa disso; Storm-Kiln Artist e Electro
entraram como Ramp e Ashling como Plan Card de DETONACAO, todas a pedido do
Felipe.

### A divisão do MULTIPLICADOR que não aconteceu

O Felipe propôs separar "dobrador de gatilho" de "copiador de mágica". A leitura
conceitual está certa e virou prosa no `musa.md` com critério de desempate, mas a
divisão foi **reprovada pelo teste de viabilidade**: só 5 cartas em Izzet dobram
o gatilho de conjurar do Vivi (Harmonic Prodigy, Wizard's Staff, Roaming Throne,
Mirror Room e Veyran), contra régua de 8. As outras 11 da query dobram gatilho de
entrada em campo, de criatura morrendo, de virar face-up, de Elementais ou de
comprar carta. 5/8 = 62%, a faixa em que a metodologia manda absorver.

### O ruling que organizou o deck inteiro

Conjurar "sem pagar o custo de mana" **alimenta o Vivi normalmente** — o gatilho
dele é sobre `cast`, não sobre custo, e as rulings do Mizzix's Mastery dizem que
as cópias são criadas *e conjuradas*. Um overload com dez instantâneas no
cemitério são dez contadores, dez pings em cada oponente e dez de storm count.
**Sequência de pilotagem:** resolver Mizzix's Mastery ANTES de ativar o `{0}` do
Vivi, porque o saque é único por turno.

O que conjurar de graça **não** faz é devolver feitiço de X com X relevante
(X = 0 obrigatório). A exceção é **Underworld Breach**, cujo escape custa o
*mana cost* da carta — por isso ela virou o segundo game changer.

### Cortes de 11/09 (6)

Astrologian's Planisphere, Goblin Electromancer, Combat Tutorial, Finale of
Promise, Chemister's Insight e Sleight of Hand. Motivos individuais em
`descartadas`.

### Calibração final declarada

| | alvo | gatilho |
|---|---|---|
| Land | 36 | `curva-baixa` |
| Ramp | 8 | `curva-baixa` |
| eixo COMBUSTIVEL | 10 | `empirico` |
| eixo RECAST | 6 | `empirico` |

Os dois `empirico` são racional de construção, **ainda não validados em mesa** —
está escrito assim no `deck.yaml` de propósito.

### Pendência conhecida

Card Advantage fecha em 11 efetivas mas **9 principais**: as duas que faltam são
Sea Gate Restoration e Valakut Awakening, MDFCs cuja face de mágica compra. O
validador sinaliza porque a matemática hipergeométrica pressupõe cartas que você
lançaria como compra, e essas duas competem com o land drop. É desvio consciente,
não lacuna, mas é a primeira coisa a revisitar depois do playtest.
