# Musa — Tannuk, Steadfast Second

> Escrito no PASSO 1, antes de escolher a primeira carta. Este arquivo é o
> contrato do deck: todo passo seguinte é conferido contra ele. Se a musa
> mudar no meio da construção, **registre a mudança aqui em vez de sobrescrevê-la**.

**Identidade de cor:** Mono-vermelho — R
**Bracket-alvo:** 3
**Turno-alvo de vitória:** T6–7
**Modo usado:** Template Completo (A)

## Estado de mesa vitorioso

T6–7. Tannuk em campo desde o T3–4 (via rock de 2 no T2). Com 9–10 manas
disponíveis, o turno vencedor é: **warpar bombas por `{2}{R}` cada, duplicá-las,
e atacar com tudo hasteado**.

Linha concreta de exemplo, com Flameshadow Conjuring já em campo:
warp Blightsteel Colossus (`{2}{R}`) → pagar `{R}` pela cópia → **dois
Blightsteel com haste, atacando dois jogadores diferentes**. Veneno letal é 10;
Blightsteel tem 11 de infect com trample. **Dois oponentes mortos por 4 manas.**

Linha alternativa de valor: warp Cityscape Leveler (`{2}{R}`) → Molten
Duplication (`{1}{R}`) → dois "destroy target nonland permanent" no cast, dois
no ataque, e 16 de trample.

Linha de saque: warp Hellkite Tyrant (`{2}{R}`) → equipar Blade of Selves
(`{4}`) → o myriad cria uma cópia atacando cada oponente, e **cada cópia rouba
todos os artefatos do jogador que ela atinge**. Sete manas, a mesa inteira
desarmada. A mudança de controle não tem duração: os tokens do myriad são
exilados no fim do combate, os artefatos ficam.

Linha de posse permanente: Sculpting Steel (`{3}`) entra como cópia de qualquer
artefato em campo — copia a bomba warpada e **fica**, sem cláusula de saída.
Helm of the Host faz o mesmo via token, desde que haja um combate extra no
mesmo turno (o F2 tem 8 fontes).

Ao final do turno as bombas originais vão para o exílio. **Isso é aceito, não
combatido:** recastá-las pelo custo cheio (Blightsteel `{12}`) nunca acontece na
prática, então o valor precisa ser todo cobrado dentro do turno — e é
exatamente isso que a duplicação faz.

## Problema estrutural do comandante

Tannuk é um **Enabler puro** (família Kaalia / Henzie): converte toda a mão em
feitiços de 3 manas e distribui haste de graça. A fraqueza natural é que
**warp é aluguel, não compra** — a permanente trapaceada evapora no end step,
então todo valor precisa ser cobrado *dentro do turno em que foi pago*.

Três subversões possíveis, e a escolha entre elas define o deck:

1. **Cobrar no ETB / cast trigger** — o valor sai antes da permanente sumir.
2. **Cobrar no combate** — o haste do Tannuk é grátis; a permanente ataca no
   turno em que chega, e multiplicadores de combate dobram a colheita.
3. **Converter aluguel em posse (blink/bounce)** — tecnicamente correto
   (mudança de zona = objeto novo = o gatilho atrasado não encontra o alvo),
   mas o pool em mono-vermelho é de ~5 cartas. **Rejeitado como eixo, mantido
   como sub-rótulo de 3–4 slots.**

O deck adota **(1) + (2)** e trata **(3)** como bônus oportunista.

Corolário de construção: Tannuk custa 4. Pela curva da CZ, reduzir
proativamente outras mágicas de custo 4 para liberar aquele turno — e como
warp custa sempre `{2}{R}`, a "curva real" do deck é achatada em 3, não na
curva impressa das cartas.

## Orçamento de mana da win con

- Peças necessárias: Tannuk (mv 4) + Flameshadow Conjuring (mv 4, hardcast)
  + Blightsteel Colossus (warp 3) + `{R}` da cópia (1)
- Total: **12 manas**
- Teto do Bracket-alvo: B3 = 35
- Cabe? **Sim, com folga de 23.** Mesmo a linha mais cara (Tannuk 4 + Moraug
  hardcast 6 + 2 warps = 16) passa. A estratégia é estruturalmente sólida.

## Eixos

> Máximo 5–6. Cada eixo carrega a query que o define — é ela que permite o
> teste de viabilidade (`scan.py --viabilidade`) e a varredura de set novo.
> `janela` é o horizonte da régua de cópias: early = 12, mid = 8, late = 5–6.

- id: BOMBA DE ALUGUEL | janela: mid | query: (t:artifact mv>=6 -t:land) or (c:r t:creature mv>=6)
- id: MOTOR DE CÓPIA | janela: mid | query: id<=r (o:"copy of that creature" or o:"copy of target artifact" or o:"copy of any artifact" or o:"copy of equipped creature") -t:land
- id: MULTIPLICADOR DE COMBATE | janela: mid | query: id<=r o:"additional combat phase" -t:land
- id: HABILITADOR DE WARP | janela: early | query: id<=r (o:"add {C}" or o:"add {R}" or o:"Treasure token") cmc<=3 -t:land

> **ALUGUEL VIRA POSSE foi rebaixado a sub-rótulo** no passo 2.5: pool mono-R de
> 7 cartas contra as 6 que a janela `late` exigiria, e metade delas (Cold
> Storage, Helvault) é lenta demais para o T6–7. As 2 cartas que sobreviveram
> foram realocadas ao eixo BOMBA DE ALUGUEL, que é a quem elas servem.

### Sub-rótulos dos 30 Plan Cards

Distribuição final dos 27 Plan Cards, depois da recalibração do passo 6:

| Sub-rótulo | Slots | Papel |
|---|---|---|
| Bomba de Aluguel — artefato | 3 | Cityscape Leveler, Myr Battlesphere, Blightsteel |
| Bomba de Aluguel — criatura vermelha | 5 | Etali, Hellkite Tyrant, Drakuseth, Ilharg, Balefire Dragon |
| **Finisher F1 — Motor de Cópia** | **8** | Sculpting Steel, Helm of the Host, Flameshadow Conjuring, Minion Reflector, Molten Duplication, Mirror March, Delina, Blade of Selves |
| **Finisher F2 — Multiplicador de Combate** | **8** | Moraug, Port Razer, Scourge of the Throne, Aggravated Assault, Hexplate Wallbreaker, Bloodthirster, Karlach, Hellkite Charger |
| Aluguel vira Posse (sub-rótulo) | 1 | Conjurer's Closet |
| Redutor de Custo | 2 | Semblance Anvil, Foundry Inspector |

> Os dois eixos de Finisher fecham em **8/8** — exatamente a régua da janela
> `mid`. Foi preciso cortar 4 bombas para chegar lá: BOMBA DE ALUGUEL estava
> com 16 cópias para uma janela que pede 8, enquanto os dois Finishers estavam
> em 5 (dentro da Armadilha das 4 cópias).

## A curva impressa mente — a curva real é 3

O relatório de calibração acusa **19 mágicas em mv 6+** contra a referência de 5
da CZ. Este é o **desvio consciente central do deck**, não uma lacuna: das 36
mágicas acima de mv 3, **26 são artefatos ou criaturas vermelhas**, e com Tannuk
em campo todas custam `{2}{R}`. A curva efetiva:

| mv | impressa | efetiva (com Tannuk) |
|---|---|---|
| 0–2 | 17 | 17 |
| 3 | 9 | **35** |
| 4 | 7 | 3 |
| 5 | 10 | 3 |
| 6+ | **19** | **4** |

Corolário de pilotagem: **sem Tannuk em campo a mão é injogável.** É o custo
aceito de um deck-Enabler, e é por isso que Ramp está cheio de rocks de 2
(descer Tannuk no T3). A proteção dele passou a ser Return the Favor — mais
barata em dinheiro, mas **não é mais grátis**: exige `{R}{R}{1}` abertos, o que
compete com o turno de warps. É a fragilidade nova aceita na revisão 2.

## Teste das 3 Perguntas, ancorado neste deck

1. **Gera a condição de vitória?** → É uma bomba warpável (artefato ou criatura
   vermelha) cujo valor sai no mesmo turno, um motor de cópia, um multiplicador
   de combate, ou trample/evasão que faz o dano conectar.
2. **Cava/seleciona para achar?** → Compra líquida ou impulse que encontre
   Tannuk, um motor de cópia, ou uma bomba. Rocks de 2 contam aqui por
   acelerarem Tannuk para o T3.
3. **Impede os oponentes?** → Remoção pontual e wipes. Atenção: o deck é
   *aggro-combo* e não quer wipe simétrico caro — os wipes precisam ser
   assimétricos ou baratos o bastante para não custar o turno de warps.

## Histórico da musa

- 2026-08-18 — versão inicial. Recalibrado no mesmo dia (passo 6). Rascunho do usuário continha 5 ideias; duas
  foram testadas e rebaixadas:
  - **"Blincar as criaturas para cheatar o warp"** — a interação é REAL
    (confirmado: mudança de zona cria objeto novo, o gatilho atrasado de exílio
    não o encontra; e Conjurer's Closet, sendo gatilho seu no mesmo end step,
    pode ser ordenado para resolver ANTES do gatilho de warp). Mas o pool em
    mono-vermelho é de ~5 cartas (Conjurer's Closet, Cold Storage, Helvault,
    Erratic Portal, Cloudstone Curio). **Morto como eixo, absorvido como
    sub-rótulo "Aluguel vira Posse" de 3 slots.**
  - **"Exile matters / payoff ao conjurar do exílio"** — o PRIMEIRO cast do
    warp é da MÃO, não do exílio; só o segundo cast (preço cheio, turno
    seguinte) dispara esses payoffs. Pool mono-R de ~8 cartas com sinergia
    fraca (Wild-Magic Sorcerer, Passionate Archaeologist, Kami of Celebration,
    Nico Minoru, Superior Foes of Spider-Man, Cleon, Nalfeshnee, Birgi).
    **Morto como eixo.** Não repropor sem que saia um payoff que dispare em
    cast-de-warp especificamente.

- 2026-08-18 (revisão 1) — **eixo MOTOR DE PING morto a pedido do usuário.**
  Não por falha do eixo (fechava 8/8 na régua), mas por **repetição de
  estratégia**: ele já pilota um deck de Vivi baseado em dano de ETB e
  triplicação de dano. Saíram Terror of the Peaks, Purphoros, Warstorm Surge,
  Impact Tremors, General Kreat, Torbran e Fiery Emancipation. Não repropor
  nenhuma delas aqui.

  Substituído por **MOTOR DE CÓPIA**, que é a ideia de "copy" do rascunho
  original do usuário, agora com fundamento verificado. Correção registrada
  para não se perder: **as cartas de cópia vermelhas não burlam o warp** — o
  gatilho atrasado do warp de fato não pega o token (objeto diferente), mas
  Flameshadow Conjuring, Molten Echoes e Mirror March exilam o token por
  cláusula própria, e Minion Reflector o sacrifica. As **únicas** cópias
  genuinamente permanentes na identidade são **Sculpting Steel** e **Helm of
  the Host** (e Prototype Portal, caro demais). Para Blightsteel isso é
  irrelevante: 11 de infect ≥ 10 de veneno letal, a cópia só precisa conectar
  uma vez.

  Ganho colateral: Minion Reflector e Molten Duplication **sacrificam** em vez
  de exilar, então gatilhos de morte disparam — é a ponte para o eixo
  "Cobrança na Morte" que ficou de fora e segue disponível como revisão futura.

- 2026-08-18 (revisão 1) — Balefire Dragon devolvido a pedido do usuário;
  Witty Roastmaster cortado para abrir o slot. Blade of Selves incluído a
  pedido, com o aviso social registrado em `decisions.md`.

- 2026-08-19 (revisão 2) — **passada de corte do usuário, 10 trocas.** O gatilho
  foi orçamento + conformidade de Bracket, não falha de eixo. Saíram:

  | Sai | Entra | Motivo do corte |
  |---|---|---|
  | Combat Celebrant | Scourge of the Throne | loop determinístico com Helm of the Host = B4 |
  | Ancient Tomb (USD 134) | Montanha | game changer caro sem equivalente budget |
  | Jeska's Will (USD 41) | Big Score | game changer caro; Big Score cobre carta + mana |
  | Deflecting Swat (USD 68) | Return the Favor | mesmo redirecionamento por USD 0,90 |
  | Birgi (USD 31) | Ruby Medallion | cortada por preço, não por função |
  | Wheel of Fortune | Magus of the Wheel | Reserved List |
  | Neheb, the Eternal | Mana Geyser | combo com Aggravated Assault = B4; mana chega tarde demais |
  | Outpost Siege | Endless Atlas | impulse caro; usuário quer compra genuína |
  | Valakut Exploration | Mask of Memory | impulse em landfall + dano do eixo morto |
  | Idol of Oblivion | Mind's Eye | win-more: exige token no turno |

  Thought Vessel foi proposta para corte e **mantida** — qualquer substituto em
  mv 2 seria outro rock de `{C}`, troca lateral sem ganho.

  Consequências estruturais registradas:
  - **Game changers caíram de 3 para 1** (só The One Ring). Sobrou orçamento de
    Bracket 3 não usado.
  - **Scourge of the Throne é dupla função** — criatura vermelha mv 6, então
    entra pelo MULTIPLICADOR mas também é BOMBA DE ALUGUEL warpável. Foi
    rotulada MULTIPLICADOR para manter o eixo em 8/8.
  - **Loops condicionais que permanecem, conscientemente:** Port Razer + Helm e
    Bloodthirster + Helm loopam *se o dano conectar* (ambos têm "can't attack a
    player it has already attacked"). Não são determinísticos, então passam no
    Bracket 3. Godo, Bandit Warlord foi explicitamente **não** incluído: ele
    tutora o Helm no ETB, o que fecharia combo de 2 cartas com tutor embutido.
  - **Return the Favor é meia carta de MOTOR DE CÓPIA** — o modo de `{1}` copia
    habilidade disparada (gatilho de ataque do Drakuseth, d20 do Ancient Copper
    Dragon). Ficou categorizada como Targeted Disruption por causa do modo de
    redirecionar, que é o que substitui a Swat.

- 2026-08-19 (revisão 3) — **Ancient Copper Dragon → Hellkite Tyrant**, achado
  do usuário no EDHREC. Mesmo mv 6, mesmo corpo 6/5, mesma warpabilidade por
  `{2}{R}`, mas o Tyrant tem **trample**, rouba artefatos e traz vitória
  alternativa. E custa USD 4,90 contra USD 123,94 — o corte de orçamento mais
  eficiente da construção inteira.

  **Regra de pilotagem registrada, porque não é óbvia:** a vitória alternativa
  ("at the beginning of your upkeep, if you control twenty or more artifacts,
  you win") é habilidade do Tyrant **em campo**. O warp o exila no end step,
  antes do upkeep chegar — **warp entrega o roubo, não o alt-win**. Para o
  alt-win é preciso hardcast (`{4}{R}{R}`) ou o token permanente do Helm of the
  Host. Flameshadow, Mirror March e Minion Reflector não servem: exilam ou
  sacrificam antes do upkeep.

  Sinergia confirmada com carta já presente: **Blade of Selves**. O myriad cria
  uma cópia atacando cada oponente, e cada cópia dispara o roubo contra o
  jogador que ela atinge — a mesa inteira num único combate. Os tokens são
  exilados no fim do combate, mas "gain control" não tem duração.

  O deck já tem **29 artefatos na lista**, então 20 no campo depois de um roubo
  de mesa cheia é alcançável — a vitória alternativa é uma segunda rota real,
  não enfeite.

  Perda aceita: os Treasures do d20 (média 10,5) eram mana explosivo de verdade
  e metade do quase-combo com Aggravated Assault. Mitigação parcial: os
  artefatos roubados costumam incluir os rocks dos oponentes, então parte do
  mana volta — e permanentemente, subtraída deles.

  `game_changer: false` confirmado no Scryfall. Vitória alternativa não é
  restrita no Bracket 3.
