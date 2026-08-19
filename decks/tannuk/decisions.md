# Decisões — Tannuk, Steadfast Second

## 2026-08-18 — Fase 0 e montagem inicial

**Contrato:** mono-vermelho · Bracket 3 · turno-alvo T6–7 · sem teto de orçamento ·
Modo A (Template Completo).

### O rascunho do usuário, item por item

| Ideia do rascunho | Veredito | Onde foi parar |
|---|---|---|
| "Jogar cartas pelo preço do warp do commander" | ✅ virou a espinha dorsal | eixo BOMBA DE ALUGUEL (14 cópias) |
| "Artefatos muito caros e criaturas muito caras" | ✅ confirmado e quantificado | 13 mágicas mv 6+ warpáveis por `{2}{R}` |
| "Efeitos fortes quando entram + haste" | ✅ virou os dois Finishers | MOTOR DE PING (8) e MULTIPLICADOR DE COMBATE (8) |
| "Exile matters / payoff ao castar do exílio" | ❌ **eixo morto** | ver abaixo |
| "Blincar as criaturas para cheatar o warp" | ⚠️ **rebaixado a sub-rótulo de 2 slots** | ver abaixo |

### Por que "exile matters" morreu

O primeiro cast do warp é **da mão**, não do exílio — a carta só vai para o
exílio no end step *depois* de já ter sido conjurada. Payoffs de
"whenever you cast a spell from exile" só disparam no **segundo** cast, pelo
custo cheio, um turno ou mais depois. O pool mono-R é de ~8 cartas
(Wild-Magic Sorcerer, Passionate Archaeologist, Kami of Celebration,
Nico Minoru, Superior Foes of Spider-Man, Cleon, Nalfeshnee, Birgi) e nenhuma
delas paga o slot. Eixo eliminado no passo 2.5.

### Por que "blink" foi rebaixado (e não eliminado)

A interação é **real e verificada**: mudança de zona cria objeto novo, e o
gatilho atrasado de exílio do warp não encontra mais o alvo. Melhor ainda —
Conjurer's Closet e o gatilho de warp disparam no **mesmo** end step e **ambos
são seus**, então você ordena a pilha para o Closet resolver primeiro. A
permanente fica no campo permanentemente.

O que matou o eixo foi o **pool**: `id<=r` retorna 7 cartas no total, e
Cold Storage e Helvault são lentas demais para o T6–7. Sobraram
**Conjurer's Closet** e **Erratic Portal**, realocadas ao eixo BOMBA DE ALUGUEL.

### A descoberta da montagem: Sunbird's Invocation

`{5}{R}` — *"Whenever you cast a spell **from your hand**, reveal the top X
cards of your library, where X is that spell's mana value."*

Warp é conjurado **da mão**, e **custo alternativo não altera o mana value da
carta**. Warpar Blightsteel Colossus por `{2}{R}` é um feitiço de MV **12** →
revela o topo 12 e conjura um feitiço grátis. É a melhor carta do deck e não
aparece em nenhuma lista genérica de Tannuk.

Mesma lógica de "reduções de custo se aplicam a custos alternativos" justifica
**Semblance Anvil** (imprint em artefato → warp de artefato por `{R}`) e
**Foundry Inspector** (`{1}{R}`).

### Recalibração do passo 6 (a correção que o validador forçou)

Primeira versão da lista tinha os dois eixos de Finisher em **5 cópias** cada —
dentro da Armadilha das 4 cópias ("estatisticamente equivale a jogar com
nenhuma") — enquanto BOMBA DE ALUGUEL tinha **16** para uma janela que pede 8.
O excedente foi redistribuído: 4 bombas cortadas, 6 Finishers adicionados.
Ambos os eixos fecharam em **8/8**, e o relatório passou a sair sem nenhum
ponto de atenção.

### Desvios conscientes registrados

| Desvio | Número | Gatilho |
|---|---|---|
| Curva mv 6+ | 18 vs ref 5 | **Warp achata a curva.** 13 das 18 custam `{2}{R}`; a curva efetiva tem 40 mágicas em mv 3 e só 5 em 6+. |
| Card Advantage | 9 vs ref 12 | Compressão do double-duty (109→100). Compensado por impulse denso (Jeska's Will, Valakut Exploration, Outpost Siege, Court of Ire) e pelo One Ring. **Ponto a monitorar no playtest.** |
| Lands | 37 vs 38 | −1 por Ancient Tomb (2 manas) + 2 MDFCs + 10 rampas de curva baixa. |
| Plan Cards | 27 vs 30 | 3 bombas warpáveis moram em Targeted Disruption (Meteor Golem, Spine of Ish Sah, Duplicant) e 2 em CA/MD. Double-duty real, não mascaramento. |

### Bracket 3 — conformidade

3 game changers exatos (The One Ring, Jeska's Will, Ancient Tomb) — no teto.
Sem mass land denial, sem chaining de turnos extras (combates extras **não são**
turnos extras). **Sword of Feast and Blood foi recusado** por formar combo
infinito de 2 peças com Aggravated Assault.

### Orçamento de mana da wincon

Tannuk (4) + Terror of the Peaks (5) + Cityscape Leveler (warp 3) +
Blightsteel Colossus (warp 3) = **15**, contra o teto de **35** do Bracket 3.
Passa com folga de 20.

---

## 2026-08-18 — Revisão 1: troca do eixo de Finisher

### Balefire Dragon devolvido

Pedido do usuário. Cortado Witty Roastmaster (a cópia mais fraca do MOTOR DE
PING, eixo que já estava sob revisão) para abrir o slot.

### MOTOR DE PING morto — e por quê

**Não por falha do eixo.** Ele fechava 8/8 na régua e o relatório saía limpo.
Morreu por **repetição de estratégia**: o usuário já pilota um deck de Vivi
baseado em dano de ETB e triplicação de dano. É Princípio 7 aplicado a um eixo
inteiro em vez de a uma carta.

Saíram: Terror of the Peaks, Purphoros, Warstorm Surge, Impact Tremors,
General Kreat, Torbran, Fiery Emancipation. **Não repropor nenhuma aqui.**

Também descartado sem entrar: **Pilotos e Veículos**. Flavor perfeito (Tannuk é
um Kavu *Pilot*, pool de 113 veículos/spacecraft), mas anti-sinérgico: Spacecraft
depende de *Station*, que é velocidade de feitiço e acumula contadores ao longo
de turnos — e a nave warpada exila no end step antes de poder ser carregada.

### A correção que eu devia ao usuário sobre cópias

Ele perguntou se copiar burla o warp. A resposta tem duas metades:

- ✅ **O gatilho atrasado do warp não pega o token.** Ele rastreia aquele objeto
  específico; o token é objeto diferente e nunca foi warpado.
- ❌ **Mas cada carta de cópia vermelha tem cláusula própria de saída.**
  Verificado no oracle: Flameshadow Conjuring, Molten Echoes e Mirror March
  dizem *"Exile it at the beginning of the next end step"*; Minion Reflector dá
  ao token *"sacrifice this permanent"*. Não é o warp que mata a cópia — é a
  própria carta de cópia.

**As únicas cópias genuinamente permanentes na identidade vermelha:**
- **Sculpting Steel** `{3}` — *"enter as a copy of any artifact on the
  battlefield"*, sem cláusula de saída. Copia a bomba warpada e fica.
- **Helm of the Host** `{4}` — token sem cláusula de saída. Com warp exige um
  combate extra no mesmo turno, porque o gatilho é "beginning of combat" e a
  bomba exila no end step. O F2 tem 8 fontes de combate extra.
- **Prototype Portal** — permanente também, mas `{X}` = mana value da carta;
  `{12}` por Blightsteel é inviável no T6-7. Registrado como upgrade opcional.

**Para o Blightsteel a distinção é irrelevante.** Veneno letal é 10; ele tem 11
de infect com trample. A cópia não precisa sobreviver — precisa conectar uma
vez. Warp (`{2}{R}`) + Flameshadow (`{R}`) = 4 manas, dois Blightsteel com
haste, **dois oponentes mortos no mesmo combate**.

### A ponte que ficou aberta para o eixo "Cobrança na Morte"

Minion Reflector e Molten Duplication dizem **"sacrifice"**, não "exile" — o
token **morre**, então gatilhos de morte disparam. O eixo A (sac outlets +
recursão de artefato via Goblin Welder / Daretti / Trash for Treasure, que
reabriria Wurmcoil Engine e Phyrexian Triniform) ficou de fora desta revisão mas
segue como a próxima candidata natural. Ele também corrigiria a falta total de
recursão do deck — hoje um wipe apaga tudo.

**Limitação registrada:** a recursão vermelha é recursão de *artefato*. Etali,
Drakuseth, Balefire e Ancient Copper Dragon não voltam do cemitério. O eixo A
serviria ~10 das 15 bombas, não as 15.

### Blade of Selves — aviso social registrado

Incluída a pedido explícito do usuário depois do aviso. Myriad faz a bomba
atacante criar uma cópia atacando **cada outro oponente** — com Blightsteel são
11 de infect nos três simultaneamente. Cabe tecnicamente em Bracket 3 (não é
game changer, não é combo infinito de 2 peças), mas **ganha o jogo sozinha** e
é o tipo de carta que redefine como a mesa te trata.

### Efeito colateral a monitorar

Com a saída do MOTOR DE PING o deck **perdeu todo o dano não-combate**. Antes
havia uma rota que ignorava bloqueador e fog; agora as duas rotas (cópia e
combate múltiplo) passam pelo combate. Mitigado por trample (Blightsteel,
Cityscape Leveler), voo (Balefire, Drakuseth, Ancient Copper Dragon,
Bloodthirster, Hellkite Charger) e Rogue's Passage. **Se aparecer uma mesa com
muro grande ou fog recorrente, é aqui que o deck trava.**

### Adiado a pedido do usuário

Análise de repetições com sauron/yshtola (Princípio 7) — ele quer revisar o deck
inteiro antes de decidir os cortes.

## 2026-08-19 — Revisão 2: passada de corte do usuário

O usuário fez a varredura de deck inteiro que havia adiado na revisão 1 e trouxe
11 propostas de corte com justificativa própria. Foi a primeira revisão dirigida
por ele, não por diagnóstico meu. Resultado: **10 trocas aplicadas, 1 proposta
recusada com argumento.**

### Conformidade de Bracket — os dois cortes que eram obrigatórios

O usuário identificou sozinho dois loops de 2 cartas que empurrariam o deck para
Bracket 4, e a leitura dele estava correta nos dois casos:

1. **Neheb, the Eternal + Aggravated Assault** — Neheb adiciona `{R}` por ponto
   de vida perdido pelos oponentes no turno; Aggravated Assault custa `{3}{R}{R}`
   por combate extra. A partir de 5 de dano o loop se paga. Escolha dele: manter
   o Aggravated Assault (que serve o eixo em qualquer configuração) e cortar
   Neheb (cujo mana só chega na pós-combate, tarde demais para financiar warps).

2. **Combat Celebrant + Helm of the Host** — o Helm cria um token cópia do
   Celebrant no começo de cada combate; o token exerta ao atacar, destrava as
   outras criaturas e gera combate extra; no combate seguinte o Helm cria outro
   token. **Não depende de dano conectar** — é determinístico. Escolha dele:
   manter o Helm, que é o coração do MOTOR DE CÓPIA, e trocar o Celebrant.

Substituto do Celebrant: **Scourge of the Throne**. Foi escolhido acima de
Relentless Assault, Full Throttle, Seize the Day e Great Train Heist por dois
motivos: é criatura vermelha mv 6, logo **warpável por `{2}{R}`** (dupla função
com BOMBA DE ALUGUEL), e o gatilho é "attacks for the first time each turn", o
que **fecha a porta do mesmo loop com o Helm**. Custo: condicional a atacar quem
tem mais vida.

**Godo, Bandit Warlord foi deliberadamente não incluído** apesar de aparecer na
busca do eixo. Ele tutora Equipment no ETB, ou seja, busca o próprio Helm —
combo de 2 cartas com tutor embutido. Não repropor.

**Loops que permanecem, conscientemente:** Port Razer + Helm e Bloodthirster +
Helm loopam, mas ambos têm "can't attack a player it has already attacked this
turn" e exigem que o dano conecte. São condicionais, não determinísticos, e por
isso ficam dentro do Bracket 3. O usuário também aceitou explicitamente
Ancient Copper Dragon + Aggravated Assault, que depende de um d20.

### Cortes por orçamento

Economia apurada: **~USD 290 de saída contra ~USD 15 de entrada.**

| Sai | USD | Entra | USD |
|---|---|---|---|
| Ancient Tomb | 134,58 | Montanha | ~0 |
| Deflecting Swat | 68,54 | Return the Favor | 0,90 |
| Jeska's Will | 41,42 | Big Score | 0,39 |
| Birgi | 31,10 | Ruby Medallion | 13,21 |
| Wheel of Fortune | Reserved List | Magus of the Wheel | 1,31 |

Nota registrada contra minha própria recomendação inicial: eu havia sugerido
**Redirect Lightning** para o slot da Swat, seguindo a indicação do usuário. Ao
apurar preço, ela estava a **USD 12,12** (hype de set novo) — mais cara que as
alternativas e funcionalmente inferior (só pega alvo único, e o custo adicional
de 5 vidas ou `{2}` a torna mais cara de conjurar do que parece). **Return the
Favor** (USD 0,90) venceu por fazer o mesmo redirecionamento e ainda ter o modo
de copiar habilidade ativada/disparada — que neste deck significa duplicar o
gatilho de ataque do Drakuseth ou o d20 do Ancient Copper Dragon. É meia carta
de MOTOR DE CÓPIA de brinde.

Ressalva honesta que o usuário aceitou: **a proteção do comandante deixou de ser
grátis.** A Deflecting Swat protegia Tannuk com o mana todo gasto; Return the
Favor exige `{R}{R}{1}` abertos, competindo com o turno de warps.

Sobre a **Birgi**: discordei do enquadramento do usuário ("carta muito cara sem
muito a agregar"). Ela agrega bastante — `Whenever you cast a spell, add {R}`
significa que cada warp se refunda, fazendo o warp custar efetivamente `{2}`, e
encadear dois warps num turno economiza 2 manas. O corte está certo **por
preço**, não por função. Registrado para não se reescrever a história depois.

### Cortes por qualidade de efeito

- **Outpost Siege** e **Valakut Exploration** — ambas impulse ("jogue neste
  turno"). Ressalva que levantei e o usuário considerou: **impulse é melhor
  neste deck do que na média**, porque Tannuk transforma qualquer artefato ou
  criatura vermelha exilada numa mágica de `{2}{R}`. Mas o Outpost Siege cobra 4
  manas por 1 carta/turno, e o dano de end step da Valakut é justamente o eixo
  MOTOR DE PING que já saiu na revisão 1 por repetição com o deck de Vivi.
  Cortes mantidos. Entraram **Endless Atlas** e **Mask of Memory** — compra
  genuína, e a Mask casa com o plano de atacar com bomba hasteada todo turno
  (equip `{1}` é barato o bastante para re-equipar na bomba nova de cada turno).

- **Idol of Oblivion** — win-more: exige token criado no turno, e o deck só faz
  token quando o motor de cópia já está online. Entrou **Mind's Eye**, escolhida
  pelo usuário acima de Case of the Crimson Pulse e Arcane Encyclopedia: mais
  lenta (5 manas), mas sem condição e sem downside numa mesa de 4.

- **Tome of Legends recusada pelo usuário**, com argumento que aceito: os
  contadores vêm do comandante entrar ou atacar, e **Tannuk não vai atacar** —
  ele é um habilitador que você quer vivo e fora do alcance de bloqueio. A carta
  serve deck de comandante agressivo; este não é.

### A proposta que eu recusei

**Thought Vessel** — o usuário propôs cortar por "não temos card draw que
justifique". A crítica ao texto está certa: "no maximum hand size" é letra morta
aqui. Mas o corpo não é. Qualquer substituto em mv 2 seria outro rock de `{C}`,
ou seja, **troca lateral sem ganho** — e é o rock de 2 que entrega Tannuk no T3,
que é a premissa de pilotagem do deck inteiro. Mantida.

### Erro meu registrado

Sugeri quatro terrenos de utilidade (Den of the Bugbear, Sokenzan, Inventors'
Fair, Buried Ruin) que **já estavam na base de 37**. O usuário pegou o primeiro.
Falta de conferência da lista de terrenos antes de recomendar — a lista de
não-terrenos foi a única que eu tinha lido. O slot do Ancient Tomb virou a 26ª
Montanha, escolha do usuário acima de Crystal Vein e Volatile Fault.

### Estado após a revisão

`validate_deck.py` sem pontos de atenção. Land 37, Ramp 10, Card Advantage 9,
Targeted Disruption 10, Mass Disruption 6, Plan Card 27, Commander 1 = 100.
Régua: BOMBA DE ALUGUEL 14, HABILITADOR DE WARP 16, MOTOR DE CÓPIA 8/8,
MULTIPLICADOR DE COMBATE 8/8. **Game changers: 1** (The One Ring) — sobrou
orçamento de Bracket 3 não usado.

### Continua em aberto

1. **Recursão zero.** O buraco estrutural mais sério do deck. Um Wrath apaga
   tudo, e as bombas warpadas vão para o **exílio**, não para o cemitério — nem
   Buried Ruin as alcança. Eixo "Cobrança na Morte" (Goblin Welder, Trash for
   Treasure, Wurmcoil Engine) segue disponível, custaria 3–4 slots.
2. **Dano não-combate zero** desde a revisão 1. Muro grande ou fog recorrente
   trava as duas rotas de vitória.
3. **Princípio 7** — repetições com sauron e yshtola (Arcane Signet, Blasphemous
   Act, Chandra's Ignition, Thought Vessel, Vandalblast) ainda não analisadas.
4. **Princípio 5** — pet card ainda não declarado.

## 2026-08-19 — Eixo PROTEÇÃO DO COMANDANTE: testado e rejeitado

Levantado por mim como prioridade 1 da fila; **rejeitado pelo usuário com
argumento correto**, e a pesquisa confirmou o argumento. Fechado — não repropor.

### Argumento do usuário
"1–2 proteções efetivamente nunca seriam usadas dentro de um jogo. Não existe
redundância suficiente para esse eixo."

### Verificação (hipergeométrica, deck de 99, ~13 cartas vistas até o T6)

| cópias | vê ≥1 até T6 | com as compras do deck (~16) |
|---|---|---|
| 1 | 13,1% | 16,2% |
| 2 | 24,7% | 29,8% |
| 4 | 43,6% | 51,2% |
| 8 | 69,0% | 77,0% |
| 12 | 83,5% | 89,5% |

Duas cópias ficam fora da mão em ~3 de cada 4 partidas. O usuário estava certo.

### O pool existe

12 cartas na identidade dão proteção incondicional a uma criatura lendária:
Commander's Plate, Lightning Greaves, Swiftfoot Boots, Mask of Avacyn, Ring of
Evos Isle, Champion's Helm, Darksteel Plate, Mithril Coat, Whispersilk Cloak,
General's Kabuto, Silver Shroud Costume, Eldritch Immunity. Um eixo de 8 (janela
`mid`) é **numericamente viável**. Registrado para o caso de o assunto voltar.

Nota: **instante de proteção em vermelho puro não existe.** A busca
`id<=r t:instant (o:hexproof or o:indestructible or o:"protection from")`
retornou 4 resultados, dos quais 3 são remoção com a palavra no texto. O eixo
seria 100% equipamento.

### Por que foi rejeitado mesmo assim

Todas as categorias já estão na referência ou abaixo: Land 37, Ramp 10, Mass
Disruption 6 (na ref); Card Advantage 9 (-3), Targeted Disruption 10 (-2),
Plan Card 27 (-3). A única doadora de 8 slots seria Plan Card, indo de 27 para
19 — o que derrubaria MOTOR DE CÓPIA e MULTIPLICADOR DE COMBATE dos 8/8 atuais
para 4–5 cada, ou seja, direto para dentro da Armadilha das 4 cópias.
**Desmontar a máquina para comprar seguro para a máquina.**

O eixo também reprova o Teste das 3 Perguntas da musa: não gera a condição de
vitória, não cava para achá-la, não impede os oponentes.

### Se um dia entrar uma só

**Commander's Plate** — `{1}` para conjurar, equip comandante `{3}`. Em mono-R
dá proteção de W, U, B **e** G, o que blanqueia Swords to Plowshares, Beast
Within, Pongify, Toxic Deluge direcionado e Cyclonic Rift. Só remoção vermelha
passa. Melhor carta do pool por margem larga — e ainda assim uma carta de 13%.

### Wipe de artefato: risco aceito conscientemente

O usuário aceitou o cenário (Vandalblast overload, Austere Command, Farewell)
como específico o bastante para não valer slots, e mantém Vandalblast no próprio
deck por preferência — escolha coerente: aceita o risco simétrico porque quer o
efeito. Também fechado.
