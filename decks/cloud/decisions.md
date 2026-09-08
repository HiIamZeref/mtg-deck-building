# Log de decisões — Cloud, Ex-SOLDIER

## 2026-09-05 — migração do precon + revisão 1

**Contexto:** Felipe trouxe o precon "Counter Blitz" (FIN) com algumas mexidas
próprias e uma lista de ~25 cartas em consideração, pedindo também varredura de
sets recentes. Musa ainda não definida.

**Achado principal (Fase 0 reversa):** a divergência clássica do WORKFLOW B. O
Felipe descreveu o deck como "Voltron + fases de combate adicionais". A
calibração da lista base mostrou outra coisa:

| Eixo | Cópias na base | Régua pede |
|---|---|---|
| CADEIA DE COMBATE | **2** | 8 |
| FERRARIA (reduzir/driblar equip) | **4** | 12 |
| Targeted Disruption | **5** | 12 |

Ou seja: o eixo que ele mais queria (combate adicional) tinha 2 cartas, e o eixo
que **viabiliza** o plano (pagar equip {8} do Colossus Hammer) tinha 4 — que
pela Armadilha das 4 cópias equivale a não existir. O deck base era 34 Plan
Cards empilhadas sem motor.

**Mudanças — 27 trocas líquidas** (28 cortes registrados, mas Open the Armory entrou e saiu na mesma sessão e nunca foi carta da lista original):

| Saiu | Entrou | Categoria | Motivo |
|---|---|---|---|
| A Realm Reborn, Inspiring Statuary, Explorer's Scope | Sword of Hearth and Home, Talisman of Conviction | Ramp | ramp de mv 6 e improvise não resolvem custo de equip |
| Mask of Memory, Secret Rendezvous, Skullclamp, Summoning Materia | Buster Sword, Akiri, Kutzil, Sram, Garruk's Uprising | Card Advantage | draw preso a conectar → draw que também protege/dá trample |
| Decimate | Swords to Plowshares, Generous Gift, Skyclave Apparition, Deflecting Swat, Winds of Abandon | Targeted Disruption | 5 → 9; Decimate exige alvos legais nos 4 tipos |
| Ultimate Magic: Meteor | Nibelheim Aflame | Mass Disruption | Meteor mata as próprias 7/5 do Sephiroth; Nibelheim é unilateral com poder 7+ |
| Aerith, Armory Automaton, Barret Wallace, Bronze Guardian, Elena, Heidegger, Hellkite Tyrant, SOLDIER Military Program, Summon: Kujata, Unfinished Business | Stoneforge Mystic, Steelshaper's Gift, Cloud Midgar Mercenary, Forge Anew, Fighter Class, Danitha Capashen | Plan Card → FERRARIA | trocar "good stuff" fora de eixo pelo motor que viabiliza o plano |
| Behemoth Sledge, Conformer Shuriken, Hero's Blade, Hero's Heirloom, Machinist's Arsenal | Belt of Giant Strength, Nettlecyst | Plan Card → LIMIAR 7 | equipamento que não cruza 7 não serve; Belt custa equip {10}−poder |
| Helitrooper, Barret Avalanche Leader, Open the Armory, Ultimate Magic: Holy | Aurelia, Waves of Aggression, Overpowering Attack, Godo, Great Train Heist, Combat Celebrant | Plan Card → CADEIA | 2 → 8 cópias de fase de combate adicional |

**Decisões sem mudança de lista:**
- **Cloud é o comandante, Tifa nas 99.** Não são partners; o precon de FIN traz
  duas faces e escolhe-se uma. Cloud foi escolhido porque é motor de draw
  garantido na Zona de Comando; Tifa é payoff tutorável.
- **Eixo ARSENAL criado e morto na mesma sessão** (ver musa.md → Histórico).
- **Terrenos em 37, não 38.** Curva com pico duplo em mv 2–3 (41 das 62 mágicas)
  e 9 fontes de ramp. Desvio de −1 dentro da tolerância declarada.
- **Targeted Disruption em 9, não 12.** Desvio consciente: o deck é o beatdown,
  e Cloud + Kutzil + Conqueror's Flail já negam janelas de resposta adversária.
  Reserva mapeada caso vire problema na mesa (ver "Em aberto").
- **Vandalblast mantido** apesar de já estar em sauron e tannuk — em Naya o
  substituto seria o modo "destroy all artifacts" do Austere Command, que já
  está na lista. Overload assimétrico não tem par real.
- **Aggravated Assault e Hexplate Wallbreaker NÃO foram propostos** — são o eixo
  MULTIPLICADOR DE COMBATE do tannuk. Substituídos por opções que o tannuk
  (mono-vermelho) não pode jogar: Aurelia, Waves of Aggression.
- **`brackets.md` da skill está desatualizado:** lista Deflecting Swat como game
  changer vermelho. `is:game-changer` no Scryfall (2026-09-05) não retorna a
  carta. O deck fechou com **0 game changers** dos 3 permitidos no B3.

**Em aberto:**
- Quantidade final da CADEIA DE COMBATE: o Felipe pediu para não fechar o número.
  Está em 8. Banco de reserva: Full Throttle, Savage Beating, Anzrag.
- Repetições do Princípio 7 pendentes de decisão dele: Swords to Plowshares
  (3ª cópia), Esper Sentinel, Three Visits, Path to Exile, Beast Within,
  Stroke of Midnight, Heroic Intervention.
- Pacote de double strike (Dáin Ironfoot, Reyav, Firion) não coube; dobraria o
  dano de comandante e é a via mais direta para o T6 virar T5.
- Super-Soldier Serum e Cloud, Planet's Champion ficaram de fora nesta rodada.

## 2026-09-05 — revisão 2: passagem do Felipe carta a carta

**Contexto:** Felipe revisou a lista da revisão 1 item por item, corrigiu premissas
minhas e definiu as trocas de alternativa que ficaram em aberto.

**Correção de metodologia (vale para todos os decks):** a definição de Mass
Disruption em `references/proportions.md` §3 estava estreita demais — exigia que
o efeito atingisse recursos *dos oponentes*. O critério correto é **alcance
global**, não direção: proteção de campo total (Teferi's Protection, Clever
Concealment) é Mass Disruption; proteção de alvo único (Zack Fair) não é.
A skill foi atualizada. O que impede o mascaramento não é a definição estreita e
sim o flag `wipe: true` + a salvaguarda dos ≥2–3 wipes reais, que são mecanismo
separado. Argumento do Felipe, e ele está certo.

**Trocas fechadas:**

| Saiu | Entrou | Motivo |
|---|---|---|
| Deflecting Swat | Return the Favor | spree: copia E/OU redireciona |
| Sword of Hearth and Home | Sword of Wealth and Power | proteção de instant+sorcery > blink não aproveitado |
| Combat Celebrant | Raph & Leo, Sibling Rivals | mesmo efeito sem o custo do exert |
| Swords to Plowshares | Stroke of Midnight ("Memories of Nibelheim", FCA) | flavor FF7, alcança pillowfort, evita 3ª repetição |
| Fighter Class | (paga o slot do Godo) | desconto exigia 5 de mana em duas etapas |
| Champion's Helm, Cloud's Limit Break, Genji Glove | Firion, Lightning Army of One | ver `descartadas` |

**Retornos que o Felipe reverteu (e estava certo):**
- **A Realm Reborn** — anexar não tapa, então cada Equipment vira fonte de mana.
  Gaea's Cradle de artefato num deck com 15+ artefatos. Eu subestimei.
- **Machinist's Arsenal, Summoning Materia, Behemoth Sledge, Hero's Blade** — eu
  tratei "cruza 7 sozinho" como filtro de entrada para equipamento. Errado:
  equipamentos **empilham**, e com FERRARIA em 11 o custo de anexar o segundo e
  terceiro é baixo. O critério certo é valor total agregado.

**Correções factuais minhas nesta sessão:**
- **Dispatch** não exige alvo tapado — ela *tapa* e depois exila com metalcraft.
  Estava sendo cotada a corte pelo motivo errado; é exílio incondicional por {W}.
- **Godo** untapa "it and all Samurai" e o deck tem **zero** Samurai. Cláusula
  morta; ele fica pelo tutor-para-o-campo. Reclassificado para eixo FERRARIA.
- **Austere Command** foi cotada a corte pelo Felipe na revisão 1 e eu a mantive
  **sem avisar**. Registrado agora: mantida porque MD estava em 4.
- **Firion** e **Lightning, Army of One** foram verificadas na revisão 1 e nunca
  receberam veredito. Ambas entraram nesta revisão.

**Decisões sem mudança de lista:**
- **Zack Fair fica Plan Card.** Pela definição nova, proteção de alvo único não é
  Mass Disruption; e §3 mantém proteção própria fora de Targeted Disruption.
- **Professional Face-Breaker fica Card Advantage.** Treasure é mana de uso único
  (§3 exclui de Ramp); o que conta é o impulse draw (§4 inclui em CA).
- **Bugenhagen fica Ramp** — §7 manda alocar no eixo mais carente, e Ramp (−2)
  está pior que CA (−1).
- **CADEIA DE COMBATE reduzida de 8 para 5** a pedido do Felipe, para abrir slots.
- **Double strike não vira eixo** — pool de 117 cartas viabiliza, mas faz o mesmo
  trabalho que ACP e um 5º eixo de multiplicadores é caminho de Clown Car.

**Em aberto:**
- **Targeted Disruption em 7 vs 12** é agora o maior desvio da lista.
- **Curva empilhada em mv 3: 24 cartas contra referência de 15.**
- Ramp em 8; A Realm Reborn (mv 6) é a peça mais cara desse pacote.

## 2026-09-05 — revisão 3: fechamento da primeira versão

**Contexto:** últimos ajustes carta a carta antes do Felipe testar na mesa.

**Auditoria de processo.** O Felipe perguntou pelo Dancer's Chakrams e ele não
estava nem na lista nem em `descartadas`. Auditando a lista original de
"considerados" dele, **8 cartas estavam órfãs** — verificadas na revisão 1 e
nunca julgadas: Blackblade Reforged, Dancer's Chakrams, Danitha New Benalia's
Light, Full Throttle, Super-Soldier Serum, Cloud Planet's Champion, Bureau
Headmaster, Reyav Master Smith. Todas receberam veredito e foram registradas.
Falha minha de registro, não de análise. **Regra para as próximas sessões: toda
carta que o usuário lista recebe veredito escrito, mesmo que seja "não".**

**Trocas:**

| Saiu | Entrou | Motivo |
|---|---|---|
| Austere Command | Blackblade Reforged | ver abaixo |
| Trailblazer's Boots | Super-Soldier Serum | mass-equip grátis a cada ataque, por {1}{W} |
| Zack Fair | Danitha, New Benalia's Light | conjura EQ/Aura do cemitério, não devolve para a mão |
| Professional Face-Breaker | Reyav, Master Smith | CA condicional demais; double strike em mv 2 |

**Austere Command — o corte com dados.** Ele obriga escolher **dois** modos e os
quatro machucam esta lista: "all artifacts" mata os 18 artefatos próprios;
"creatures mv<=3" mata 17 das 21 criaturas; "creatures mv>=4" mata Cloud, Tifa,
Sephiroth e Godo. Não existe combinação segura. Carta de deck reativo num deck
que é o agressor. Felipe optou por **não repor com outro wipe** (Tragic Arrogance
foi oferecida e recusada) — o preço registrado é MD em 5 e **apenas 2 wipes
reais**, o mínimo absoluto da salvaguarda, e a perda da única resposta em massa
a encantamento (relevante porque pillowfort trava a cadeia de combate).

**Blackblade Reforged — por que eu deveria ter proposto na revisão 1.** +1/+1 por
terreno, com 37 terrenos, é +7/+7 no turno 6–7. No Cloud 4/4 isso é 11/11, e o
equip **legendary {3}** é barato num deck com 12 lendárias: 5 manas totais para
cruzar o limiar, contra os 9 do Colossus Hammer sem Ferraria.

**Interações verificadas nesta sessão:**
- **Double strike dobra os gatilhos, não só o dano.** Tifa dispara no passo de
  first-strike damage (combate adicional concedido mais cedo) e Vincent replica
  o dano em cada oponente duas vezes. Isso é o que justifica o Reyav.
- **Os três Clouds convivem.** A regra das lendárias é por **nome completo**;
  "Cloud, Ex-SOLDIER", "Cloud, Midgar Mercenary" e "Cloud, Planet's Champion" são
  nomes distintos. Mas o texto de Cloud, Planet's Champion cita o próprio nome,
  então só beneficia a si mesmo — respondendo a dúvida do Felipe na revisão 1.

**Estado final da v1:**
```
Land 37 | Ramp 8 | CA 10 | TD 7 | MD 5 | Plan Card 32 | Commander 1
LIMIAR 7 16 | FERRARIA 13 | CONECTAR 12 | CADEIA DE COMBATE 5
Bracket 3 confirmado — 0 game changers dos 3 permitidos
```

**Em aberto para a próxima rodada (depois dos testes):**
1. **Targeted Disruption em 7 vs 12** — desvio que atravessou as três revisões.
2. **Curva entalada:** 44 cartas entre mv 2–3, apenas 10 entre mv 4–6. O sintoma
   esperado na mesa é turno 4/5/6 jogando uma carta de 3 e sobrando mana.
3. **Card Advantage quase todo condicionado a conectar** — Harmonize é a única
   refuel incondicional. Se o deck travar contra um blocker grande, não reabastece.
4. **2 wipes reais** — sem margem.
5. Candidatos de saída já mapeados, todos mv 3 com função coberta: Behemoth
   Sledge, Summoning Materia, Sword of Feast and Famine, Darksteel Plate.

---

## Sessão 2026-09-08 — migração para schema 4 e reescrita dos eixos

### O que a releitura de rótulos encontrou (passo 4.5)

Double-duty que a regra de uma-categoria-só proibia registrar:

| Carta | Era | Virou | Motivo |
|---|---|---|---|
| Vandalblast | `Mass Disruption` | `[Mass Disruption, Targeted Disruption]` | é o exemplo citado no `proportions.md` §7 para contagem dupla |
| Winds of Abandon | `Targeted Disruption` | `[Targeted Disruption, Mass Disruption]` | mesma estrutura, direção oposta |
| Bugenhagen, Wise Elder | `Ramp` | `[Ramp, Card Advantage]` | dork e compra por upkeep |
| Kutzil, Malamet Exemplar | `Card Advantage` | `[Card Advantage, Mass Disruption]` | "opponents can't cast spells during your turn" é stax global |
| Conqueror's Flail | `Plan Card` | `[Plan Card, Mass Disruption]` | mesmo texto; com FERRARIA em 14, anexar é trivial |

Targeted Disruption saiu de 7 (DESVIO SIGNIFICATIVO) para 8 sem trocar carta.
`wipe: true`: Vanquish the Horde, Nibelheim Aflame, Winds of Abandon, Vandalblast.
`finisher: true`: Cloud, Tifa, Vincent — e a lista de finishers do `musa.md`
estava desatualizada, nomeando Genji Glove e Aurelia, cortadas na revisão 2.

**Papel do comandante: payoff.** Cloud é recompensado por ter equipadas atacando
e por cruzar 7 — logo o deck precisa de enablers, que é onde FERRARIA e ARSENAL
estão.

### A reescrita dos eixos — conduzida pelo Felipe

A estrutura antiga não sobreviveu ao schema 4, e por dois motivos diferentes.

**1. LIMIAR 7 não aceitava um `papel`** porque continha enablers e payoffs
juntos — 17 cópias contra régua de 8. Eu propus dividir em dois eixos. **O
Felipe propôs outra coisa e estava certo:** como a FERRARIA torna trivial
empilhar dois equipamentos, cruzar 7 não é recurso escasso, é consequência.

Medido antes de aceitar (board típico T6: 5 artefatos, 1 encantamento, 6
terrenos, 3 cores):

| Atacante | 1 equip | 2 equips | 3 equips |
|---|---|---|---|
| Cloud / Tifa (4/4) | 56% | **91%** | 99% |
| Vincent · Lightning · Akiri · Kutzil (3/3) | 38% | **82%** | 97% |

Todo par que falha no Cloud contém Darksteel Plate ou Lightning Greaves — as
duas peças com zero de poder. Fora essas, **dois equipamentos quaisquer cruzam 7
em 100% dos casos**.

**Erro meu, registrado:** eu tinha reintroduzido por baixo, como contagem
("só 7 cartas cruzam 7 sozinhas"), a premissa que o Felipe já havia derrubado na
revisão 2 — *"equipamento não precisa cruzar 7 sozinho"*. O alarme de 7/8 era
artefato da premissa, não achado. Com ela caindo, minha objeção ao eixo ARSENAL
(que dependia de "16 esconde que só 7 cruzam") caiu junto.

**2. CONECTAR eram duas coisas coladas.** Revisão carta a carta feita pelo
Felipe, com 8 das 12 leituras dele corretas de primeira. As quatro correções:

- **Conqueror's Flail** — é +1/+1 por **cor entre permanentes** (≈3), não por
  terreno (isso é o Blackblade Reforged).
- **Sword of Feast and Famine** — proteção de uma *cor* também significa **não
  pode ser bloqueada por criaturas daquela cor**: contra mesa verde/preta é
  evasão, não só proteção.
- **Red XIII** e **Garruk's Uprising** — o Felipe leu os dois como "buff para
  equipadas". Nenhum dos dois dá poder: dão **trample**. Não é buff, é evasão —
  e são as duas únicas fontes de trample para o time inteiro. A própria musa já
  os nomeava no estado de mesa vitorioso.

Regra verificada nas rulings (Scryfall) a pedido do Felipe: permanente com phase
out *"can't attack or block"*, e atacante que sai de fase é **removido do
combate**. **Clever Concealment nunca ajuda a conectar** — é blindagem pura.

Separando CONECTAR: **blindagem** são 6 cartas, e as 6 já eram contadas em
`categoria` (2 Mass Disruption, 3 ARSENAL, 1 Card Advantage) — um eixo contaria
o mesmo trabalho duas vezes. O que sobra é **evasão**, e são **5**.

### Estrutura final

```
FERRARIA (enabler, 14/12) -> ARSENAL (enabler, 16/12) -> EVASAO (enabler, 5/8)
   -> ATACANTES (payoff, 7/8) -> ATAQUES ADICIONAIS (enhancer, 7/8)
```

`LIMIAR 7` e `BLINDAGEM` viraram **critérios transversais** — sem orçamento de
slots, usados como desempate na escolha de uma carta. Mesmo padrão que a
recursão no deck da Y'shtola.

**ARSENAL ressuscitou.** Tinha sido morto em 05/09 por virar balde genérico sob
a regra de uma-categoria-só; o schema 4 revogou a regra, e a sobreposição com
EVASÃO caiu de 6 cartas para 3 quando CONECTAR foi separado.

Consequência registrada: Bugenhagen, Lifestream's Blessing e Nibelheim Aflame
**ficaram sem eixo**. São payoffs do limiar, não atacantes — a função delas é
integralmente carregada pela `categoria` (Ramp/CA, CA, Mass Disruption), e o
critério do limiar é o que explica por que estão neste deck e não em outro.

### Achado que fica aberto

**EVASÃO 5/8 é a maior lacuna do deck**, e estava invisível dentro de um
CONECTAR inflado de 12. O deck tem 16 equipamentos para transformar o Cloud num
14/14 e **5 cartas** para impedir que um 1/1 o segure. Ironia estrutural: o
**Colossus Hammer**, enabler de limiar mais icônico da lista, faz a criatura
*perder* flying.

`calibracao` não declarada nesta sessão.

### Revisão dos eixos abertos — EVASÃO 5 → 7

Duas descartadas foram reabertas porque o **motivo do corte envelheceu**, não
porque a carta mudou:

- **Trailblazer's Boots** tinha sido cortada como *"evasão real, mas o EQ de
  menor impacto da lista"*. O veredito foi dado quando evasão não era medida por
  eixo nenhum. Volta — e o Felipe tem a carta física do precon.
- **Machinist's Arsenal** tinha sido cortada em 05/09 por *"mv 5 com equip {4}:
  caro demais para o turno-alvo 7"*, e voltou na revisão 2 pelo critério de valor
  agregado. Sai de novo pelo motivo original.

| Entra | Sai |
|---|---|
| Kodama of the West Tree | Danitha, New Benalia's Light |
| Trailblazer's Boots | Machinist's Arsenal |

**Kodama of the West Tree** `[Ramp]` + `eixo: [EVASAO]` — trample para todas as
modificadas **e** busca terreno básico toda vez que uma modificada conecta. Tapa
os dois desvios abertos no mesmo slot: EVASÃO 5→6 e Ramp 8→9.

**Precisão registrada sobre o corte da Machinist's Arsenal.** A leitura do Felipe
foi *"o Nettlecyst faz a mesma coisa e bem melhor"*. Certo na **forma** — as duas
trazem corpo próprio e escalam com artefatos — mas não em poder bruto: Machinist's
Arsenal dá **+2/+2 por artefato** contra **+1/+1 por artefato e/ou encantamento**
do Nettlecyst. Com 6 artefatos e 1 encantamento são +12/+12 contra +7/+7. O que
decide é o preço de **relocar para o Cloud**: 9 manas (mv 5 + equip {4}) contra 5
(mv 3 + equip {2}). A conclusão não muda; o motivo correto é curva, não potência.

**Full Throttle rejeitada de novo, agora com número.** O Felipe perguntou se
valia trocá-la pela Overpowering Attack. Não: o **freerunning {2}{R}** dispara
sempre que o comandante conectou, que é o plano do deck — Overpowering Attack
custa 3 na prática. A taxa de mana por combate é idêntica (3), mas Full Throttle
exige **6 de uma vez** num turno em que você também quer anexar peças, com
turno-alvo 6–7. Se o eixo for reforçado, a carta é a **Karlach, Fury of
Avernus** — motor que dá combate adicional **todo turno**, não feitiço de uma vez.

Custo medido da Trailblazer's Boots no critério do limiar: ela é o **terceiro
equipamento com zero de poder** e derruba a taxa de "dois equipamentos cruzam 7"
de **90,8% para 86,8%** no Cloud/Tifa (77,2% no Vincent-tier). Preço aceito em
troca de evasão que não perde dano para bloqueador.

### Estado após esta revisão

Land 37 · Ramp 9 · CA 11 · TD 8 · MD 8 · Plan Card 31 · double-duty 5/8.
FERRARIA 13/12 · ARSENAL 16/12 · **EVASÃO 7/8** · ATACANTES 7/8 ·
ATAQUES ADICIONAIS 7/8.

Aberto: Targeted Disruption 8/12 é agora o maior desvio da lista, e
`calibracao` segue sem declaração.
