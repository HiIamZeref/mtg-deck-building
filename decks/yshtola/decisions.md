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

---

## Sessão 2026-09-08 — migração para schema 4 + revisão dos eixos de cópia e prisão

### Migração de schema (WORKFLOW B, passo 4.5)

Primeiro deck do repo em `schema: 4`. Migrar foi **reler os rótulos**, não
acrescentar campos — eles tinham sido atribuídos sob a regra antiga de "uma
categoria só".

**O achado da releitura:** Propaganda, Ghostly Prison, Norn's Annex e Painful
Quandary estavam como `Plan Card`. O `proportions.md` §3 **nomeia Propaganda e
Ghostly Prison como exemplos de Mass Disruption** (taxação em massa). Mass
Disruption saiu de 3/6 — o maior desvio declarado da revisão 1 — para 7 efetivo
sem trocar nenhuma carta. O desvio nunca existiu: era erro de rotulagem.

Outros double-duties declarados: Cornered by Black Mages `[Plan Card, Targeted
Disruption]` (o edict é metade da carta) e Bolas's Citadel `[Plan Card, Card
Advantage]`.

**Papéis.** Comandante = **payoff** (o deck precisa de enablers: mágicas MV ≥ 3,
redutores, corpos). Multiplicação de Pingue = `enhancer` · Vida→Dreno = `payoff`
· Prisão e Taxa / Cost Reducer / Proteção = `enabler`.

**Finishers** (`finisher: true`): Debt to the Deathless, Exsanguinate e
**Bolas's Citadel** — decisão do Felipe, e o "estado de mesa vitorioso" do
`musa.md` foi atualizado para nomeá-lo, como a regra exige.

**Bug corrigido no `musa.md`:** as queries dos eixos tinham as contagens coladas
nelas e o `scan.py --viabilidade` lia `INVIÁVEL` em 4 dos 5 eixos. Rodando
limpas: pool de 13 (Vida→Dreno), 187 (Prisão), 271 (Proteção). **Nenhum eixo
morre por falta de pool** — estavam subpreenchidos, não inviáveis.

### A interação que mudou a leitura do eixo de cópia

Pergunta do Felipe: o Rite of Replication consegue copiar *a cópia* da Y'shtola?
Verificado nas rulings oficiais (Scryfall), e a resposta separa três casos:

- **Token feito "except it isn't legendary"** (Multiversal Recruitment, Quantum
  Misalignment, Irenicus) → *"If the copied creature is a token, the tokens
  created copy the original characteristics of that token as stated by the
  effect that created that token."* → os novos tokens saem **não-lendários**.
  ✅ **Funciona sem quebrador nenhum.**
- **Spark Double copiando a Y'shtola** → *"this exception is copiable. If
  something else copies Spark Double later, that copy also won't be legendary."*
  ✅ **Funciona.**
- **Chameleon copiando a Y'shtola** → a exceção dele é *"except his name is
  Chameleon"*; o token sai **lendário e com o mesmo nome do original**.
  ❌ **Não funciona** — legend rule mata um dos dois.

Consequência: **Rite of Replication não é "morta sem habilitador"**, como estava
registrado. Ela é morta só quando o único corpo disponível é a Y'shtola real ou
o Chameleon. Fica no deck (decisão do Felipe: flavour + carta do precon), e a
avaliação dela sobe.

Segunda consequência: **Council of Reeds virou redundante e saiu.** Não porque o
Mirror Box faz o mesmo (Mirror Box cobre permanentes, Council só criaturas —
Mirror Box é mais largo), mas porque 5 das 6 cartas de cópia driblam a legend
rule sozinhas. Sobram Sakashima + Mirror Box para os dois casos residuais.

### Mirror Box e o teto de combate

Ruling: *"tokens que são cópias de criaturas não-token melhoram o bônus que
essas criaturas recebem"*. Com Rite kickado na Y'shtola **real** (legal com o
Mirror Box em campo), os 5 tokens saem **lendários** → +1/+1 cada = 3/5
vigilance, e a Y'shtola real vira **8/10 vigilance** (2/4, +1 de lendária, +5 de
mesmo nome). 23 de dano em combate **e** 12 de dreno por feitiço MV ≥ 3.

Nuance registrada: o anthem premia cópia **lendária**. Token não-lendário
(Multiversal, Quantum, Irenicus) fica 2/4 seco — pinga igual, não ataca.
**Mirror Box e Rite são um par; Mirror Box e Quantum Misalignment não são.**

### Glamdring, Foe-hammer

Pedida pelo Felipe. Três correções à descrição inicial dele, todas a favor: é
**estática** (não depende de ataque), equip {2} (não {3}), e a restrição real é
cobrir só instantâneas/feitiçarias — que são **20 das 31 mágicas MV ≥ 3** do
deck. Redução mexe no *total cost*, não no *mana cost*, então todo feitiço
continua MV ≥ 3 e continua ligando a comandante.

É duas cartas: **Gleam of Death** {3}{U} é MV 4, **liga o gatilho**, cava
instantâneas/feitiçarias, e o equipamento fica no exílio para depois. Não chega
a Card Advantage: mill 6 num deck com 22 instantâneas/feitiçarias devolve ~1,3
carta, abaixo do "≥2 líquidas" da §3.

### Prisão e Taxa — reforço com freio declarado

Filtro que definiu os candidatos: o eixo é `enabler` e cada peça deveria **ser
ela mesma um gatilho** — não-criatura, MV ≥ 3. Isso elimina os Propagandas em
corpo de criatura (Windborn Muse, Archon of Absolution, Baird): não ligam a
comandante.

**Entraram:** Collective Restraint (Domain = taxa {3} fixa, 50% acima de
Propaganda, com Plains/Island/Swamp na base) e Sphere of Safety (escala com
encantamentos; 9 na lista, tipicamente 3–4 em campo no T7 = taxa real {4}–{5} —
carta de late, não de mid).

**Isolation Cell rejeitada**, apesar do interesse inicial do Felipe: taxa
*feitiço de criatura*, não ataque. Não compra os turnos que o eixo existe para
comprar, e paga o preço social de parecer stax do mesmo jeito.

**Freio social (Princípio 0.5):** o Felipe não quis encher o eixo por causa do
hate que pillowfort atrai na mesa dele. Motivo legítimo — virou `alvo: 7` com
gatilho `empirico` em vez de ficar como lacuna acusada para sempre.

### Pingers independentes — corte parcial, não total

Leitura inicial do Felipe: cortar os três para abrir espaço a cópias.
Diagnóstico contrário, com um critério que os separa: **Papalymo é criatura MV 2
— conjurá-lo não liga a Y'shtola. Cornered by Black Mages e Transpose são
não-criatura MV 3: conjurá-los já é um gatilho, ou seja, eles se pagam.**
Transpose ainda tem Rebound (dois tokens e dois gatilhos de uma carta) e
Cornered carrega o edict, que é um Targeted Disruption. Saiu só o Papalymo.

### Entradas e saídas

| Entra | Sai |
|---|---|
| Glamdring, Foe-hammer | Council of Reeds |
| Quantum Misalignment | Sublime Epiphany |
| Irenicus's Vile Duplication | Papalymo Totolymo |
| Mirror Box | South Wind Avatar |
| Collective Restraint | Forbid |
| Sphere of Safety | Stormscape Familiar |

**Amazing Acrobatics mantida** por pedido do Felipe (carta física), contra a
minha proposta de corte.

### Estado após a revisão 4

Land 37 · Ramp 10 · CA 12 · **TD 9** · **MD 9** · Plan Card 30.
Saldo de double-duty: 8 de 8 (no limite do orçamento).
Multiplicação de Pingue **11/8** — e, o que importa mais, **6 cópias confiáveis
da Y'shtola contra 3 antes da revisão**. Vida→Dreno 8/8. Prisão e Taxa 7/8.
Cost Reducer 5/6. Proteção 3/6.

**Duas lacunas abertas, ainda sem gatilho declarado:** Targeted Disruption caiu
para 9/12 (Forbid e Sublime Epiphany saíram) e Mass Disruption subiu para 9/6 —
o deck trocou interação pontual por parede. Fica para a próxima sessão decidir
se é decisão ou acidente.

### Ajuste — The Wind Crystal entra no lugar de Transpose

**Correção de leitura minha, registrada porque muda a avaliação da carta:** eu
havia afirmado que Transpose entregava "dois tokens e dois gatilhos de uma carta
só". Os dois gatilhos estão certos (duas conjurações, ambas MV 3); **os dois
tokens não**. O oracle condiciona o token a *"if this spell was **cast from your
hand**"*, e o Rebound conjura **do exílio** — a segunda conjuração não cria
token. Transpose é 1 token, não 2.

**Por que Transpose e não Cornered by Black Mages** (a alternativa que o Felipe
considerou): Cornered é um dos **9 Targeted Disruption** do deck, pelo edict.
Cortá-la levaria TD de 9 para **8/12**, aprofundando a lacuna aberta na revisão
desta mesma sessão. Cortar Transpose mantém TD em 9.

Perda registrada: o segundo gatilho da Y'shtola e um outlet de descarte, que
alimentava o **Mayhem do Chameleon** ({2}{U} do cemitério se a carta foi
descartada no turno) e a recompra do Emet-Selch.

**The Wind Crystal** {2}{W}{W} entra com `eixo: [Cost Reducer, Vida -> Dreno]` —
desconto de {1} em mágicas brancas (**18 cartas do deck**, incluindo a própria
comandante e Debt to the Deathless), dobra todo ganho de vida (logo dobra o
dreno de Vito/Sanguine/Enduring) e é mana sink que dá lifelink + flying ao time
de cópias. Não-criatura MV 4 → liga a comandante. Flavour de Final Fantasy.

**Cost Reducer fecha em 6/6.** Rejeitadas nesta rodada, com motivo:
Boon Reflection (estritamente pior que The Wind Crystal — 1 mana a mais, duas
linhas de texto a menos) e o pacote Epicure of Blood / Cliffhaven Vampire /
Marauding Blight-Priest (drenam **1** fixo em cada oponente, não a quantidade —
é o South Wind Avatar que acabou de sair).

### Achados do report do eixo Vida -> Dreno (ainda abertos)

1. **Os três multiplicadores são de alvo único.** Vito, Sanguine Bond e Enduring
   Tenacity dizem os três *"**target opponent** loses that much life"*. A
   Y'shtola pinga **cada** oponente; eles drenam **um**. Numa mesa de 4, o eixo
   multiplica um terço do que o deck produz, e concentra o dano num só jogador.
   O pool WUB não tem substituto direto: as 8 cartas que atingem "cada oponente"
   ao ganhar vida drenam **1 ponto fixo**. A única exceção é **Vizkopa
   Guildmage** (habilidade ativada, {1}{W}{B}).
   Candidata que resolve por outra porta, não escolhida agora: **Bloodletter of
   Aclazotz** — dobra a perda de vida de cada oponente no seu turno.
2. **O enabler deste eixo é o outro eixo.** As fontes de ganho de vida são
   Y'shtola, Kambal e as próprias mágicas de dreno. O insumo escala pelo eixo de
   cópia: com 6 cópias, um feitiço MV ≥ 3 ganha 12 de vida. **Vida→Dreno nunca
   melhora sozinho** — melhora quando Multiplicação de Pingue entrega.

### Estado final da sessão

Land 37 · Ramp 10 · CA 12 · TD 9 · MD 9 · Plan Card 30 · double-duty 8/8.
Multiplicação de Pingue 10/8 · Vida→Dreno 9/8 · **Cost Reducer 6/6 ✅** ·
Prisão e Taxa 7/8 · Proteção 3/6.

`calibracao` deixada **em aberto por decisão do Felipe** — nenhum alvo declarado
nesta sessão. Os desvios seguem sendo cobrados pelo validador até ele jogar e
poder usar o gatilho `empirico` com detalhe real de mesa.

---

## Sessão 2026-09-16 — três entradas do Felipe e fim do eixo de Proteção

**Contexto.** O Felipe trouxe três cartas para entrar (Bloodletter of Aclazotz,
Curiosity, Notion Thief) e uma lista de seis para revisar (Amazing Acrobatics,
Cornered by Black Mages, Eel Umbra, Frantic Search, Selfless Savior, Swiftfoot
Boots).

### Entradas (escolha do Felipe, oracle e rulings verificados)

- **Bloodletter of Aclazotz** {1}{B}{B}{B} → `Plan Card`, eixo `Vida -> Dreno`.
  Sai de `considerando`. Resolve o furo registrado em 09-08 (os três
  multiplicadores do eixo drenam **um** oponente): dobra a perda de vida de
  **cada** oponente no seu turno. Y'shtola passa a tirar 4; Debt to the Deathless
  tira 4X. Ruling: não altera o dano causado, só a vida perdida. Custos: só no
  seu turno; criatura (não liga a comandante); {B}{B}{B}.
- **Curiosity** {U} → `Card Advantage`. Sai de `descartadas`: o motivo
  (Princípio 7, repetia com o Vivi) deixou de existir — o Felipe a tirou do
  Vivi. Ruling: compra uma carta **cada vez** que a criatura causa dano a um
  oponente → o gatilho da Y'shtola compra 3 por feitiço MV ≥ 3 numa mesa de 4.
- **Notion Thief** {2}{U}{B} → `Card Advantage`. **Game changer** — o deck passa
  a 2 de 3 (Bolas's Citadel + Notion Thief), segue Bracket 3. A restrição antiga
  "sem game changers absurdos" foi relaxada pelo Felipe para esta carta. Repete
  com o Sauron (Princípio 7) — aceito, sem substituto equivalente.

### Eixo PROTECAO morto (opção A, escolhida pelo Felipe)

3/6 desde a revisão 1, nunca reforçado: Armadilha das 4 cópias. Saem **Eel
Umbra, Selfless Savior e Swiftfoot Boots** (esta também repetia em 3 decks).
A resiliência passa a ser a redundância de cópias. Custo assumido: Curiosity e
Helm of the Ghastlord ficam expostas a remoção pontual na Y'shtola.

Alternativas rejeitadas: manter só Swiftfoot Boots fora de eixo (B); manter o
eixo e cortar Frantic Search + Cornered + Amazing Acrobatics (C — derrubaria
Targeted Disruption de 9 para 7/12).

### Frantic Search — diagnóstico do rótulo

Entrou no eixo `Cost Reducer` porque a query do eixo inclui literalmente
*"untap up to three lands"*: MV 3 que devolve 3 terrenos = gatilho **grátis** da
Y'shtola + segunda mágica para Alphinaud/Alisaie. O Felipe discorda dos dois
rótulos, com razão: não reduz custo de nada e é looting (Velocity), não CA.
Também repete com Vivi e Sauron. **Corte acordado**; o substituto é a próxima
decisão, e a prioridade é Targeted Disruption (9/12).

### Estado após as trocas

Land 37 · Ramp 10 · CA 13 · TD 9 (principal 8) · MD 9 (principal 3) ·
Plan Card 28 · double-duty 8/8. Eixos: Multiplicação de Pingue 10/8 ·
Vida→Dreno 10/8 · Cost Reducer 6/6 · Prisão e Taxa 7/8. 2 game changers.

### Revisão das Targeted Disruption (2026-09-17)

Retrato antes da troca: **9 TD = 2 counters + 7 remoções** (uma delas, Cornered
by Black Mages, só como categoria secundária).

- Counters: Disallow, Amazing Acrobatics.
- Remoção: Swords to Plowshares, Snuff Out, Void Rend, Stroke of Midnight,
  Vindicate, Imprisoned in the Moon, Cornered by Black Mages.

Leitura: a remoção está sólida (4 instantâneas, 3 respondem a artefato ou
encantamento, 8 das 9 cartas ligam a comandante). **Cornered é a remoção mais
fraca**: é sacrifício e o oponente escolhe, então raramente tira a ameaça real.
O lado fraco são os counters. Sem o eixo de Proteção, segurar um counter virou
a única forma de proteger a Y'shtola quando ela carrega Curiosity ou Helm.

### Frantic Search → Absorb (escolha do Felipe)

**Absorb** {W}{U}{U} → `Targeted Disruption`. Counter duro, MV 3 (liga a
comandante), e os 3 de vida ganhos alimentam Vito, Sanguine Bond, Enduring
Tenacity e The Wind Crystal. O deck passa a **3 counters + 7 remoções**.

Consequência registrada: **Cost Reducer cai de 6 para 5/6**. Frantic Search
contava no eixo só por causa da query; na leitura do Felipe (que é a correta)
o eixo sempre teve 5 cartas de redução de verdade.

Estado: Land 37 · Ramp 10 · CA 13 · TD 10 (principal 9) · MD 9 (principal 3) ·
Plan Card 27 · double-duty 8/8.

### Cornered by Black Mages → Utter End (escolha do Felipe)

**Utter End** {2}{W}{B} → `Targeted Disruption`. Instantânea que exila qualquer
permanente não-terreno; MV 4 liga a comandante. Troca um sacrifício de escolha do
oponente por remoção real.

Custo registrado: Cornered também era um token de Wizard que pinga. Multiplicação
de Pingue cai de 10 para **9/8**, Plan Card para **26** e o saldo de double-duty
para 7/8.

Estado: 3 counters (Disallow, Amazing Acrobatics, Absorb) + 7 remoções reais
(Swords, Snuff Out, Void Rend, Stroke of Midnight, Vindicate, Imprisoned in the
Moon, Utter End). Land 37 · Ramp 10 · CA 13 · TD 10 · MD 9 (principal 3) ·
Plan Card 26.

### Amazing Acrobatics → Cryptic Command (proposta do Felipe)

O Felipe propôs um plano melhor que o meu. Eu havia sugerido abrir um 4º counter
cortando Card Advantage. Ele dividiu em duas trocas: (1) **melhorar** o counter
fraco no mesmo slot e (2) abrir o 4º counter (Render Silent) no excedente de CA.

**Cryptic Command** {1}{U}{U}{U} → `Targeted Disruption`. Mantém o counter duro
da Acrobatics, e o modo de virar 1–2 criaturas passa a virar **todas** as dos
oponentes. Soma compra e bounce como opções. MV 4 liga a comandante.
Carta física do Felipe sai por pedido dele (a proteção de 08-12 não vale mais).

Custo registrado: pede {U}{U}{U}, com 18 fontes azuis nos terrenos. O deck já
tem 8 mágicas com {U}{U} ou mais.

### Dig Through Time → Render Silent (escolha do Felipe)

**Render Silent** {W}{U}{U} → `Targeted Disruption`. 4º counter; além de anular,
o oponente não conjura mais nada no turno, o que serve de freio contra combo.
MV 3 liga a comandante.

**Dig Through Time** sai porque o Delve exila do cemitério as mesmas
instantâneas e feitiços que o Emet-Selch quer reconjurar, e o Frantic Search, que
enchia o cemitério, já tinha saído. Into the Story fica: compra 4 e depende do
cemitério dos oponentes, não do seu.

### Estado final das Targeted Disruption

**4 counters** (Disallow, Absorb, Cryptic Command, Render Silent) +
**7 remoções** (Swords to Plowshares, Snuff Out, Void Rend, Stroke of Midnight,
Vindicate, Imprisoned in the Moon, Utter End) = 11/12. CA 12/12.
