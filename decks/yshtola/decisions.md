# Decisões — Y'shtola, Night's Blessed

## 2026-08-12 — Sessão 1: import, calibração e diagnóstico da musa

**Contexto.** O Felipe pediu para reorientar o deck em torno da musa "cópias da
Y'shtola", motivado pelo set Marvel Super Heroes (MSH/MSC, 26/06/2026).

### O que foi feito

- Deck importado (100 cartas exatas) e oracle text preenchido via Scryfall.
- Categorias derivadas do oracle. Calibração rodada.

### Achados

1. **O eixo-musa tem 0 cartas reais.** Papalymo Totolymo e Queza, Augur of
   Agonies estavam rotulados "Yshtola Copy", mas nenhum dos dois copia nada —
   são pingers/drenos independentes. O eixo existia só na intenção.

2. **Clown Car: 14 eixos rotulados** contra o máximo de 5–6 do Princípio 6.
   **Todos os 14 caem na Armadilha das 4 cópias** (≤4 cartas cada). O deck não
   tem um plano; tem catorze meios-planos.

3. **A trava do gatilho.** Y'shtola só pinga com noncreature MV ≥ 3. Contagem
   real: **28 mágicas ligam** (30 contando Exsanguinate e Torment of Hailfire
   com X ≥ 1), **18 não ligam** — e as que não ligam são justamente o pacote
   barato de ramp e interação (Sol Ring, 3 Talismans, Arcane Signet, Fellwar
   Stone, Thought Vessel, Swords to Plowshares, Curiosity, Mystic Remora).

4. **A trava da lenda.** Copiar a carta pura mata uma das duas pela legend rule.
   Descobertos os três contornos e, principalmente, os dois **quebradores da
   regra**: Council of Reeds (MSH) e Sakashima of a Thousand Faces.

5. **Mass Disruption em 3/6** e **Plan Card em 25/30** (desvio significativo).

6. **1 game changer** (Bolas's Citadel). A lista já é legalmente **Bracket 3**
   (o teto é 3 GCs). Sobram 2 slots de GC, que o Felipe optou por **não** usar
   com tutores/cartas "absurdas".

### Decisões tomadas

- **"Pinger" NÃO é cortado.** O Felipe cotou o eixo à corte. Diagnóstico
  contrário e registrado: Papalymo e os tokens de Wizard replicam a habilidade
  da Y'shtola **sem** a trava de MV ≥ 3, o que os torna a redundância funcional
  barata do eixo de cópia — exatamente o que a Armadilha das 4 cópias exige.
  Absorvido em **MULTIPLICACAO DE PINGUE**.
- **"Stax" + "Spell Punish" fundidos** em **PRISAO E TAXA** (4 e 3 cópias
  isoladas → acima do limiar quando juntos).
- **Cost Reducer mantido e promovido.** Redução de custo não altera mana value,
  então reducers aumentam o número de gatilhos por turno em vez de anulá-los.

- **"Kefka's Tower" resolvido:** é o print de Final Fantasy de **Bolas's
  Citadel** (informado pelo Felipe). Corrigido no `deck.yaml` com `nota`.
- **Bracket 3 confirmado pelo Felipe**, com a ressalva explícita: *sem tutores
  rápidos nem game changers "absurdos"*. Registrado como restrição do deck.
- **Orçamento:** sem teto rígido; recomendar o melhor e decrementar sob demanda.

## 2026-08-12 — Pesquisa EDHREC (pedida pelo Felipe)

Fonte: `edhrec.com/commanders/yshtola-nights-blessed`. Temas adotados pela
comunidade: **Control (2.9K) · Spellslinger (1.8K) · Lifegain (1.1K) ·
Burn (827)**.

### Achados que mudam o plano

1. **Delney, Streetwise Lookout** (+31% sinergia) — *"If a triggered ability of a
   creature you control with power 2 or less triggers, that ability triggers an
   additional time."* **Y'shtola é 2/4 — power 2.** Delney **dobra o pingue
   dela**. E dobra Papalymo (1/2), Kambal (2/3), Council of Reeds (2/2) e os
   tokens de Wizard (0/1). É "mais uma cópia de cada pinger" em uma carta de 3.
2. **Rite of Replication** (+14%) — kicker {5} cria **cinco** cópias. Com Council
   of Reeds ou Sakashima em campo, são cinco Y'shtolas. MV 4 (kicker não muda
   mana value), então ela mesma liga o gatilho.
3. **Multiversal Recruitment é a carta nova nº 1** do comandante no EDHREC — a
   comunidade chegou ao mesmo eixo de cópia por conta própria.
4. **O ganho de vida da Y'shtola é texto morto hoje.** O deck ganha vida e não
   faz nada com ela. Pool de conversão vida→dreno em WUB: **12 cartas**
   (Vito, Sanguine Bond, Exquisite Blood, Cliffhaven Vampire, Marauding
   Blight-Priest, Vizkopa Guildmage, Starscape Cleric, Oloro, Defiant Bloodlord,
   Epicure of Blood, + Enduring Tenacity e South Wind Avatar já na lista).
5. **Enduring Tenacity e South Wind Avatar estavam cotadas a corte pelo Felipe** —
   são justamente as duas peças desse motor que ele já tem.

## 2026-08-12 — Pesquisa do eixo de recursão (pedida pelo Felipe)

O Felipe tinha desistido do eixo por "não achar redundância suficiente" para o
Emet-Selch. **O diagnóstico é de enquadramento, não de pool.** Ele procurou
*motores* de recursão — em Esper são poucos e caros. A redundância está nos
**feitiços que se recuperam sozinhos**.

Contagem real em WUB (`f:commander`):
- **81** cartas que permitem castar do cemitério (motores)
- **100+** feitiços **não-criatura de MV ≥ 3** com flashback/escape/rebound/
  jump-start/foretell/aftermath/disturb

### O fato de regra que faz o eixo valer

**Custo alternativo não muda mana value.** Um flashback de MV 4 castado do
cemitério por {1}{U} **continua MV 4** e **liga a Y'shtola de novo**. Cada carta
de flashback/rebound MV ≥ 3 é, portanto, **dois gatilhos por carta**. O eixo de
recursão não é "valor"; é um **multiplicador de pingue disfarçado de compra**.

Ressalva: **foretell não dá dois casts** (é diluição de custo entre turnos, um
único cast). Flashback, jump-start e rebound dão dois de fato.

### Motores verificados (WUB)

| Carta | Custo | Leitura |
|---|---|---|
| Emet-Selch of the Third Seat | {2}{U}{B} | recasta instant/sorcery do GY **sempre que oponentes perdem vida** — ou seja, a cada pingue. O melhor motor para este deck. |
| Gale, Waterdeep Prodigy | {2}{U} | ao castar instant/sorcery da mão, casta do GY o *outro* tipo. Motor repetível barato. |
| Emet-Selch, Unsundered | {1}{U}{B} | transforma com 14 cards no GY → joga cartas do GY na sua vez. Lento, mas teto alto. |
| Yawgmoth's Will | {2}{B} | turno único explosivo, MV 3 (liga a Y'shtola). Não é game changer. |
| The Mirari Conjecture | {4}{U} | cap. III copia todo instant/sorcery do turno. **Atenção: cópia não é cast — não gera pingue.** |
| Founding the Third Path | {1}{U} | MV 2, não liga o gatilho. Baixa prioridade aqui. |

### Feitiços auto-recursivos com double-duty (o achado importante)

Estes **não precisam de orçamento de eixo** — ocupam slots que o deck já precisa
preencher em Card Advantage / Mass Disruption / Targeted Disruption, e entregam
o segundo gatilho de graça:

| Carta | MV | Categoria que já preenche | Casts |
|---|---|---|---|
| Divine Reckoning | 4 | **Mass Disruption** (buraco 3/6) | 2 (flashback) |
| Doomskar | 5 | **Mass Disruption** (buraco 3/6) | 1 (foretell) |
| Deep Analysis | 4 | Card Advantage | 2 (flashback) |
| Chemister's Insight | 4 | Card Advantage | 2 (jump-start) |
| Memory Deluge | 4 | Card Advantage | 2 (flashback) |
| Echo of Eons | 6 | Card Advantage (wheel) | 2 (flashback) |
| Consuming Vapors | 4 | Targeted Disruption | 2 (rebound) |
| Mystical Teachings | 4 | Tutor / TD | 2 (flashback) |
| **Cackling Counterpart** | 3 | **MULTIPLICAÇÃO DE PINGUE** | 2 (flashback) |
| **Multiversal Recruitment** | 4 | **MULTIPLICAÇÃO DE PINGUE** | 2 (flashback) |
| **Quantum Misalignment** | 5 | **MULTIPLICAÇÃO DE PINGUE** | 2 (rebound) |

### Conclusão estrutural proposta

Recursão **não precisa ser um eixo próprio**. É um **critério de seleção**
aplicado às categorias que o deck já vai preencher de qualquer jeito. Isso
libera o 5º eixo para **Vida → Dreno**, que *precisa* de slots dedicados (Vito e
Sanguine Bond não fazem mais nada além disso). O Felipe fica com as duas coisas
sem estourar o Princípio 6.

### Outras cartas de alta sinergia verificadas

Emet-Selch of the Third Seat (+45%, recasta instant/sorcery do cemitério quando
oponentes perdem vida), Lyse Hext (+44%, noncreature spells custam {1} menos),
G'raha Tia, Scion Reborn (+30%), Hermes, Overseer of Elpis (+21%), Circle of
Power (+33%, mais um token de Wizard pinger), Relic of Legends (+43%, já na
lista), Aetherflux Reservoir (wincon alternativo de lifegain).

### Cartas avaliadas e ainda não decididas (pool do eixo de cópia)

Quebradores da legend rule: Council of Reeds {2}{U}, Sakashima of a Thousand
Faces {3}{U}. Cópias não-lendárias: Multiversal Recruitment {3}{U} (+flashback),
Quantum Misalignment {4}{U} (+rebound), Spark Double {3}{U}, Irenicus's Vile
Duplication {3}{U}, Helm of the Host {4} (motor repetível), Loki, Lord of
Misrule {3}{U} (cópia em massa — finisher), Multiversal Incursion {5}{U}{U}.
Cópias por renome: Chameleon, Master of Disguise {3}{U} (+mayhem), Impossible
Man {2}{U}, Taskmaster, Mercenary Mimic {2}{U}{B}. Pingers extras: The Destined
Black Mage {2}{B}, Circle of Power {3}{B}. Cópia de habilidade: Echo, Perceptive
Prodigy {2}{U}.

## 2026-08-12 — Revisão 1 (final, após decisões do Felipe)

O Felipe revisou a tabela Tirar|Colocar linha a linha. **9 cortes aceitos,
5 recusados, 4 entradas seguradas, 2 substituições dele.**

### Aceito e aplicado

Cortes: Mai, Scornful Striker · Diabolic Tutor · Torment of Hailfire ·
Hullbreaker Horror · Cut a Deal · Tataru Taru · Krile Baldesion ·
Authority of the Consuls · Black Mage's Rod.

Entradas: Council of Reeds · Sakashima of a Thousand Faces ·
Multiversal Recruitment · Rite of Replication · Spark Double ·
Chameleon, Master of Disguise · Vito, Thorn of the Dusk Rose · Sanguine Bond ·
Emet-Selch of the Third Seat.

### Recusado pelo Felipe (cartas mantidas) — **não repropor sem motivo novo**

- **Baleful Strix, Stormscape Familiar, Fellwar Stone, Bender's Waterskin,
  Scavenger Grounds** — mantidas por decisão dele.
- **Delney, Streetwise Lookout** — segurada por **preço**; ele não tem a carta.
  O efeito (dobrar gatilho de power ≤2) segue sendo o melhor upgrade isolado do
  deck. Repropor quando/se o preço deixar de ser barreira.
- **Toxic Deluge e Divine Reckoning** — wipes segurados. Consequência
  registrada: **Mass Disruption fica em 3/6**, o maior desvio da lista. É
  decisão consciente dele, não lacuna acidental.

### Substituições propostas pelo Felipe (melhores que as minhas)

- **Valeria Richards, Precocious** {3}{U} em vez de Lyse Hext. Melhor escolha:
  reduz noncreature em {1} **e** compra no primeiro noncreature de cada turno —
  tapa Cost Reducer e Card Advantage no mesmo slot.

### Princípio 7 — Curiosity, Ophidian Eye e Sigil of Sleep cortadas

Repetiam com o deck do Vivi. **Concordo com o corte, com uma ressalva
registrada:** as duas primeiras eram o motor de compra mais forte do deck —
o gatilho da Y'shtola é *"deals 2 damage to each opponent"*, então cada feitiço
MV ≥ 3 comprava **3 cartas** (uma por oponente).

O pool de "dano não-combate → compra" em WUB tem só **13 cartas**. Substituto
funcional escolhido: **Helm of the Ghastlord** {3}{U/B}. Custo honesto da troca:
MV 4 contra MV 1 da Curiosity — a função sobrevive, mas muito mais lenta.

**Alternativa ainda não usada: Tandem Lookout** {2}{U}. Soulbond com a Y'shtola
dá o mesmo texto de compra, é MV 3 (liga o gatilho ao ser castada) e, por ser
criatura, não sofre o 2-por-1 das auras. Candidata forte para o próximo slot.

### Estado após revisão 1

Land 37 · Ramp 10 · CA 11 · TD 10 · **MD 3** · Plan 28. Cinco das seis
categorias na referência. Eixo central em 9 cópias (janela mid pede 8).
1 game changer (Bolas's Citadel).

Lacunas conhecidas e assumidas: Mass Disruption 3/6 · Prisão e Taxa 5/8 ·
Proteção 3/6 · Cost Reducer 4/6.

### Ajuste — Stroke of Midnight no lugar de Deadly Rollick

Pedido do Felipe: ele tem a carta física (print de Final Fantasy).

**Concordo, e por um motivo além da disponibilidade:** Stroke of Midnight
{2}{W} destrói **qualquer nonland permanent**, não só criatura. Este deck vive
de encantamentos de prisão e precisa responder a Enchantment/Artifact adversário
— Deadly Rollick não fazia isso. MV 3 continua ligando a Y'shtola.

Contrapartida registrada: Deadly Rollick sai **de graça** quando você controla o
comandante (e ainda assim é MV 4, ligando o gatilho sem gastar mana). Stroke
cobra 3 e dá um token 1/1 ao oponente. Troca de **eficiência de mana por
flexibilidade de alvo** — correta para este deck.
