# Musa — Vivi Ornitier

> Contrato do deck. Escrito na Fase 0 de 2026-09-10, deck construído do zero.
> Se a musa mudar, a mudança é **registrada no histórico**, nunca sobrescrita.

**Identidade de cor:** Izzet — UR
**Bracket-alvo:** 3 (Upgraded)
**Turno-alvo de vitória:** T7
**Modo usado:** a definir no passo 3 (Portão 3)
**Papel do comandante:** **enabler**

## A musa: o poder do Vivi É a sua contagem de storm

Vivi Ornitier é 0/3 e tem duas habilidades que são a mesma habilidade lida de
dois jeitos:

```
{0}: Add X mana in any combination of {U} and/or {R}, where X is Vivi's power.
     Activate only during your turn and only once each turn.
Whenever you cast a noncreature spell, put a +1/+1 counter on Vivi
     and it deals 1 damage to each opponent.
```

Cada mágica não-criatura conjurada faz **quatro coisas ao mesmo tempo**:

| | efeito |
|---|---|
| +1 contador | o saque de mana do próximo turno cresce |
| 1 dano em cada oponente | o relógio anda |
| +1 na contagem de storm | a próxima mágica copia mais |
| +1 de mana futura | o Vivi se autofinancia |

**O poder do Vivi e a contagem de storm do turno são literalmente o mesmo
número.** Não existe carta que faça uma coisa e não a outra. Essa é a musa.

### O achado que reescreve o esboço: storm não alimenta o Vivi

Cópias **não são conjuradas**. Thousand-Year Storm, Prismari the Inspiration,
Bonus Round, Narset's Reversal e o próprio keyword Storm (Flusterstorm,
Amphibian Downpour) criam cópias — e cópia nenhuma põe contador no Vivi, dá o
ping, ou soma na contagem de storm das mágicas seguintes.

O que alimenta o Vivi é **conjurar de novo**, e é isso que o pacote de cemitério
faz: Past in Flames, Lier, Will of the Jeskai (modo flashback), Mizzix's Mastery
e Arcane Bombardment todos dizem *cast*. Cada recast é contador, ping, storm
count e mana.

> **Consequência de construção:** o pacote de cemitério é enabler e paga o deck
> inteiro. O pacote de storm é **enhancer** — multiplica o efeito das mágicas,
> não o motor. Enhancer sem enabler é multiplicar zero
> (`proportions.md` seção 3).

### O que o storm multiplica, então: o finisher

Cópia de mágica de X **mantém o valor de X escolhido no original**. Uma cópia de
Crackle with Power com X=3 entrega outros 15 de dano em três alvos, de graça.
Então o pacote de cópia não é decorativo: ele é o enhancer **da wincon**, não do
motor. Thousand-Year Storm com contagem 5 transforma um Crackle X=3 em cinco
Crackles X=3.

> 🚨 **A face escura da mesma regra.** Conjurar "sem pagar o custo de mana"
> obriga X = 0 (ruling oficial do Mizzix's Mastery, conferido em 10/09). Isso
> significa que **Mizzix's Mastery, Arcane Bombardment e Omniscience não
> recuperam feitiço de X** — só o transformam em zero. Os que recuperam são os
> que dão **flashback pelo custo de mana**: Past in Flames, Lier e o modo de
> flashback do Will of the Jeskai, onde você paga o {X} de novo e escolhe o
> valor.

## Estado de mesa vitorioso

**T7. A wincon primária é o feitiço de X**; o ping é o amaciador que faz o X
necessário caber no orçamento.

Turnos 4–6: Vivi em campo desde o T3–T4, engordando com cantrips. Cada mágica
tira 1 de cada oponente (2 com Harmonic Prodigy). Ao fim do T6 a mesa está
tipicamente entre 20 e 28, e o Vivi entre 8 e 12 de poder.

T7, o turno da vitória, nesta ordem:
1. Conjura as mágicas baratas da mão gastando **terrenos e rituais** — cada uma
   engrossa o Vivi e dispara o ping.
2. **Só então** ativa o `{0}` do Vivi, uma única vez, pelo poder já inflado.
3. Com essa mana, conjura o finisher: **Crackle with Power** com X=3 (11 manas,
   15 de dano em cada um dos três oponentes) ou **Jaya's Immolating Inferno**
   com X grande (X de dano em cada um de três alvos).

**As sete finishers declaradas** (`finisher: true`), fechadas em 11/09:

| Finisher | Como fecha |
|---|---|
| **Crackle with Power** | 5X de dano a cada um de até X alvos; X=3 por 11 manas mata três oponentes em 15 |
| **Comet Storm** | mesma coisa em **instantânea**, com multikicker por alvo extra |
| **Jaya's Immolating Inferno** | X em cada um de até três alvos; exige o Vivi vivo por ser Legendary Sorcery |
| **Banefire** | alvo único, mas com X≥5 não pode ser contraespelada nem prevenida |
| **Chandra's Ignition** | converte o poder do Vivi em dano a cada oponente e varre o board no mesmo gesto |
| **Niv-Mizzet, Parun** + **Niv-Mizzet, Visionary** | o plano B: infinito de duas peças por 12 manas |

**Repeated Reverberation** não é finisher, mas é o que transforma Banefire em
vitória de mesa: ela copia **duas** vezes, e cópia de feitiço de X mantém o X.

### O plano B e o Bracket

Parun pinga a cada compra; Visionary compra a cada dano não-combate a oponente.
Juntos são **infinito de duas peças por 12 manas** — permitido no Bracket 3
porque é inequivocamente late game. Decisão do Felipe em 10/09: os dois ficam,
como backup para a mesa que contiver o storm.

Curiosity, Ophidian Eye e Tandem Lookout formam o mesmo infinito com o Parun por
menos mana. Se algum dos três entrar, a conta de "combo só no late game" precisa
ser refeita.

## Problema estrutural do comandante

Vivi tem três fraquezas, e todas são a mesma fraqueza vista de ângulos
diferentes:

1. **Ele começa em zero.** Um Vivi recém-descido não adiciona mana nenhuma. O
   deck não pode ter uma curva normal — ele precisa de densidade agressiva de
   mv 0–1 para ligar o motor no mesmo turno em que o Vivi desce.
2. **A mana é um saque, não uma torneira.** Uma ativação por turno, só no seu
   turno. Ter 20 contadores não ajuda se você já ativou. Isso obriga o deck a
   carregar mana **de fora do Vivi** — rituais, Treasures, Dramatic Reversal —
   para conjurar as mágicas que engordam o Vivi *antes* do saque.
3. **Ele é um 0/3 e é o deck inteiro.** Sem ele não há mana explosiva nem ping.

**A subversão são os cantrips que se pagam.** Uma mágica de mv 1 que compra uma
carta custa líquido zero cartas e entrega contador + ping + storm + mana futura.
É a única forma de peça que resolve as três fraquezas de uma vez, e é por isso
que este deck é de **velocity**, não de card advantage clássico
(`proportions.md` seção 4).

## Orçamento de mana da win con

- Peças do caminho mínimo: Vivi (3) + Crackle with Power X=3 (11)
- Total: **14 manas**
- Teto do Bracket 3: **35**
- Cabe? **Sim.** Sobram ~21 manas para as mágicas baratas que engordam o Vivi
  entre o T4 e o T7 — e o próprio Vivi devolve mana ao orçamento a cada turno,
  o que na prática empurra o teto para cima.

## Eixos

*(5 eixos — depois da morte do IGNICAO em 11/09 e da troca BLINDAGEM → ENXAME em 02/10. A cadeia causal do deck, e cada elo é um eixo.)*

```
COMBUSTIVEL (enabler)     -> cada cast barato = contador + ping + storm count + mana
      v
RECAST (enabler)          -> o cemiterio devolve magias para serem CONJURADAS de novo
      v
DETONACAO (payoff)        -> o feitico de X converte a mana acumulada em dano letal
      ^
MULTIPLICADOR (enhancer)  -> copia o feitico de X e dobra o gatilho do Vivi
ENXAME (enabler)          -> cada cast gera um bloqueador: voce chega vivo ao turno 7
```

- id: COMBUSTIVEL | papel: enabler | janela: early | query: id<=ur mv<=2 -t:creature -t:land (o:"draw a card" or o:"draw two cards" or o:"scry" or o:"look at the top")
- id: RECAST | papel: enabler | janela: mid | query: id<=ur -t:land (keyword:flashback or o:"gains flashback" or o:"has flashback" or o:"cast target instant or sorcery card from your graveyard" or o:"you may cast it from your graveyard")
- id: MULTIPLICADOR | papel: enhancer | janela: mid | query: id<=ur -t:land (o:"copy it" or o:"copy that spell" or o:"copy target instant" or o:"triggers an additional time" or keyword:storm)
- id: DETONACAO | papel: payoff | janela: late | query: id<=ur -t:land (m:{X} o:"damage" or o:"damage to each opponent" or o:"damage equal to the number of instant")
- id: ENXAME | papel: enabler | janela: mid | query: id<=ur -t:land o:"whenever you cast" (o:"noncreature" or o:"instant or sorcery") o:"create" o:"token"

### Fronteiras declaradas entre os eixos

- **COMBUSTIVEL exige que a mágica se pague.** Uma mágica de mv 1 que não
  compra nem filtra é combustível de storm mas custa uma carta da mão; ela entra
  pelo eixo a que serve (DETONACAO, BLINDAGEM), não por este.
- **ENXAME é defesa, nunca wincon.** As fichas existem para segurar ataque
  enquanto o motor anda e para o deck seguir produzindo algo quando o Vivi cai.
  Nenhuma carta do eixo ganha `finisher: true`, e amplificador de fichas (anthem)
  não entra por ele. Decisão do Felipe em 02/10.
- **ENXAME só conta ficha de criatura.** Storm-Kiln Artist aparece na query mas
  faz Treasure: é Ramp. *Critério de desempate:* gatilho de **não-criatura**
  (Saheeli, Third Path Iconoclast) antes de **instantânea ou feitiço** (Young
  Pyromancer, Talrand), porque é o mesmo gatilho do Vivi — Signets e encantamentos
  também viram bloqueador.
- **A proteção do Vivi mora em Targeted Disruption, não em eixo.** Redirects e
  counters (Bolt Bend, Return the Favor, Deflecting Swat, Flusterstorm) neutralizam
  a mágica do oponente e por isso são TD; o Vivi protegido é efeito colateral.
  Proteção pura (hexproof, phase out) não conta em TD (`proportions.md` §3). Alvo
  de TD subiu para 14 em 02/10 por isso.
- **DETONACAO é "converter o motor em dano letal simultâneo", e sozinho.** Redefinido
  em 11/09: a definição antiga era "feitiço de X", mas o eixo vinha sendo preenchido
  por conversores que não são X. Entram as cartas que, por si só, transformam a
  contagem de casts ou a mana acumulada em dano em **cada** oponente. Ficam de fora
  os dois Niv-Mizzet (precisam um do outro, e já são `finisher`) e The Emperor of
  Palamecia (precisa transformar e atacar). **Piso declarado: pelo menos 5 dos
  membros têm de ser feitiço de X que acerta jogador** — é a wincon primária do
  Portão 1, e sem esse piso a régua fecharia sozinha sem o plano existir.
  Shatterskull Smashing é X mas só acerta criatura e planeswalker, então não conta
  no piso.
- **MULTIPLICADOR guarda duas famílias, e elas não valem o mesmo.** Dobrar o
  **gatilho do Vivi** multiplica o motor inteiro — contador, ping e mana, em toda
  mágica não-criatura. Copiar a **mágica** multiplica só aquela mágica, mas se ela
  for o finisher, ganha o jogo. *Critério de desempate:* dobrador entra primeiro,
  copiador depois. Não viram dois eixos: testado em 11/09, só **5 cartas** em Izzet
  dobram o gatilho de conjurar (Harmonic Prodigy, Wizard's Staff, Roaming Throne,
  Mirror Room e Veyran), contra régua de 8 — a faixa em que a metodologia manda
  absorver em vez de criar eixo. Mesmo precedente do LIMIAR 7 no cloud.
- **MULTIPLICADOR é enhancer e vem por último.** Enhancer sem enabler é
  multiplicar zero: nenhuma carta entra aqui antes de COMBUSTIVEL e RECAST
  fecharem as suas réguas.

## Teste das 3 Perguntas, ancorado neste deck

1. **Gera a condição de vitória?** → é uma mágica não-criatura barata que
   engorda o Vivi, é mana para pagar o X, ou é o próprio finisher.
2. **Cava para achar a condição?** → substitui a si mesma enquanto engorda o
   Vivi (cantrip), ou devolve mágicas do cemitério para serem reconjuradas.
3. **Impede os oponentes de vencerem antes?** → remoção pontual, counter ou
   redirect (que também protegem o Vivi), ou ficha que bloqueia o ataque.

## Histórico da musa

- **2026-09-10 — versão inicial.** O deck anterior deste comandante era de
  **ping** (Fated Firepower + dobradores de dano vermelho). O Felipe concluiu
  que Kuja, Genome Sorcerer serve melhor àquele plano e reaproveitou o Vivi para
  spellslinger/storm. O pool desta sessão é a soma das cartas do deck de ping
  com as cartas novas.
- **2026-09-10 — o esboço da musa foi corrigido em um ponto.** O Felipe escreveu
  que as mágicas baratas serviriam "como combustível para o nosso storm,
  multiplicando a quantidade de vezes que eu posso castar um Lightning Bolt".
  Verificado: storm **copia**, não conjura, então as cópias não voltam para o
  motor do Vivi. O eixo de storm foi reclassificado de enabler para enhancer, e
  o pacote de cemitério assumiu o papel de enabler que o storm parecia ter.
- **2026-09-11 — IGNICAO morreu como eixo.** Ele existia para "mana de fora do
  Vivi", mas a revisão carta a carta mostrou que não era motor nenhum: dos seis
  membros, dois estavam mal rotulados (Astrologian's Planisphere acelera o próprio
  Vivi; Goblin Electromancer reduz custo e não adiciona mana), e dos quatro
  restantes, The Emperor of Palamecia e Sorcerer Class já contavam como **Ramp por
  categoria** e Snap e Frantic Search já pertenciam a outros eixos. Era a categoria
  Ramp usando outro nome. Os rituais que o justificariam nunca chegaram a entrar.
  Storm-Kiln Artist e Electro entraram como **Ramp**, Ashling como Plan Card de
  DETONACAO, e nenhuma carta saiu do deck por causa da morte do eixo. Órfãs:
  Astrologian's Planisphere e Goblin Electromancer.
- **2026-10-02 — BLINDAGEM morreu como eixo; nasceu o ENXAME.** Inspiração: o
  precon Quick Draw (Stella Lee), que gera fichas ao conjurar. O Felipe notou que
  o deck não se defendia de ataques e que boa parte da "proteção" era resposta,
  que já mora em TD. Dois rótulos estavam errados: Riptide Laboratory devolve o
  Vivi para a mão (zera contadores) e Mistrise Village protege mágica de counter;
  nenhum mantinha o Vivi em campo. A proteção do Vivi passou a ser TD (alvo 14);
  as quatro proteções puras (Slip Out the Back, Magic Damper, Swiftfoot Boots,
  Hexing Squelcher) ficaram sem eixo e em disputa no bloco de cortes. A musa não
  mudou: wincon segue feitiço de X com storm, e as fichas são defesa, não plano C.
  Viabilidade do ENXAME: 43 no Scryfall contra régua 8.
- **2026-09-10 — wincon primária decidida pelo Felipe: feitiço de X.** O ping
  fica como amaciador, não como fecho. Turno-alvo T7. Os dois Niv-Mizzet ficam
  como plano B.
