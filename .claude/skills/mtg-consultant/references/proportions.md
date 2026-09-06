# Proporções, Categorias e Matemática (coração numérico)

> **Leia este arquivo sempre que for montar, analisar ou diagnosticar as contagens de um deck.** Ele contém todos os números, definições e a régua de cópias da metodologia. As fontes são a The Command Zone #658 (CZ) e o BDD (Based Deck Department). **A CZ é a fonte dos números; o BDD é o método de derivação e a fonte dos gatilhos de desvio.** A divergência real é de apenas dois pontos — régua de cópias e contagem de terrenos — e em ambos existe um default (12/8/5–6 e 38). Todo o resto que o BDD traz é aditivo, não concorrente.
>
> **Regra inviolável:** nunca invente um número de Magic com conhecimento de treino. Se algo não está aqui nem na skill, sinalize como ponto a validar.

---

## 1. Template de categorias da CZ (a fonte dos números)

Contagens-base recomendadas para a maioria dos decks ("Nova Era" — partidas mais rápidas, custos médios mais baixos):

| Categoria | Deck completo (99/100) | Função primária |
|---|---|---|
| **Lands** | **38** (base) | garantir land drops iniciais, evitar mulligans forçados |
| **Ramp** (permanente) | **10** (escalável a 12 se a curva exigir) | avanço incremental e permanente de mana |
| **Card Advantage** (líquido) | **12** | manter tração de recursos na mão |
| **Targeted Disruption** | **12** | responder a ameaças individuais e combos de pilha/campo |
| **Mass Disruption** | **6** | quebrar simetria de tabuleiros opressores |
| **Plan Cards** (sinergia/wincon) | **30** | tema, sinergia principal e finalizadores |
| **Comandante** | **1** | motor estratégico garantido na Zona de Comando |

A soma teórica é **108 cartas**; como o formato limita a 100, o template **exige** double-duty/overlap para comprimir (ver seção 7). O double-duty não é gambiarra: é a técnica que reconcilia rigor matemático com expressão temática — e o excedente de **8** (108 − 100) é literalmente o *orçamento* de cartas dobradas que o template pressupõe.

> ⚠️ **Este template substitui o template antigo da skill v1 (`12/4/3/3/1/10`), que está aposentado.** O `12/4/3/3/1/10` era a versão anterior e foi substituído pelo CZ (38/10/12/12/6/30 no deck completo; CZ÷3 no micro-deck).

**Curva de mana da CZ (referência, exclui terrenos, inclui o custo do comandante):**

| CMC | Qtd. de mágicas |
|---|---|
| 1 | 9 |
| 2 | **18 (pico)** |
| 3 | 15 |
| 4 | 10 |
| 5 | 5 |
| 6+ | 5 |

Soma das mágicas = 62; +38 terrenos = 100. Pico planejado no custo 2, com declínio drástico acima de 4 para não perder tempo aos turnos de Mass Disruption adversária (T5–6). Regra prática: se o comandante custa 4, reduza proativamente outras mágicas de custo 4 para liberar aquele turno. Casos especiais aceitam curvas diferentes (Reanimator/Big Ramp com mais 6+; spellslinger de baixíssimo custo concentrando custo 1 e cortando ramp permanente).

---

## 2. Conversão para o micro-deck (CZ ÷ 3)

O Modo B (Micro-Deck do BDD) constrói primeiro um núcleo de 33 cartas — aproximadamente o terço do deck que se vê numa partida média ("Regra de 1/3") — e replica ×3 (com cartas semelhantes, não cópias idênticas — Singleton). Os números são a CZ÷3:

| Categoria | Deck completo (99) | Micro-deck (÷3) |
|---|---|---|
| Lands | 38 | ~12–13 |
| Ramp | 10 | ~3 |
| Card Advantage | 12 | ~4 |
| Targeted Disruption | 12 | ~4 |
| Mass Disruption | 6 | ~2 |
| Plan Cards | 30 | ~10 |

> **Tolerância ±1–2 cartas por categoria — princípio explícito, não nota de rodapé.** Um deck **95% alinhado funciona muito bem**. O que importa é a **proporção**, não o número exato. No micro-deck ×3 é normal um bloco ter 12 e outro 13 terrenos somando ≈38 — está correto. Não force o número exato à custa da qualidade das cartas.

**Goldfishing focado:** teste mãos só com o núcleo de 33 antes de expandir. Falhar rápido no núcleo expõe falhas estruturais com muito menos variância do que testar 99 cartas. O Golbez do BDD usa o mesmo método para validar conceitos antes de ampliar.

---

## 3. Definições de cada categoria

### Lands (38)
Garantia de land drops. "Coma seus vegetais": comece em 38 e só reduza após justificativa. Ver calibração completa na seção 8.

### Ramp (10, escalável a 12) — **permanente**
Avanço **permanente** de mana (dorks, rocks, land ramp). **Rituais de mana de uso único (Dark Ritual, Jeska's Will) NÃO contam na cota de 10** — são picos temporários sem progressão de turno; servem como combustível de combo, não como base. A curva/perfil do ramp deve **espelhar o custo do comandante**: comandante de custo baixo → ramp de 1; comandante de 4 no T3 → rocks de 2; o BDD resume "a curva do comandante dita exclusivamente o pacote de ramp". 10 fontes ≈ ~54% de ter ≥1 acelerador na mão de abertura.

### Card Advantage (12) — **vantagem líquida** (ver seção 4 para o contraste com Velocity)
Conjurar 1 carta e acabar com **≥2 cartas adicionais** na mão (ganho líquido). **Contam:** Wheel of Fortune e similares; Phyrexian Arena; Night's Whisper / Divination; Impulse Draw (exílio temporário com janela de uso = compra direta); efeitos tipo "Ring tempts you" que descartam a mão e compram 4. **NÃO contam (são Velocity/Selection ou outra coisa):** Ponder, Brainstorm, Preordain, Serum Visions, Opt (trocas 1-por-1); Faithless Looting (gasta 1 para filtrar 3); Mind Stone; Sensei's Divining Top; Teferi's Ageless Insight; Sylvan Library **salvo** se o jogador pagar ativamente os 4 de vida por carta. Decks de menor potência individual ou sinergia mais lenta precisam de volume **proporcionalmente maior** que 12.

### Targeted Disruption (12)
Sacrificar exatamente 1 carta própria para neutralizar exatamente 1 recurso do oponente: remoção pontual, counters, bounce, phasing pontual, destruição de terra utilitária, exílio direcionado de cemitério. **Proteções próprias (Heroic Intervention, Snakeskin Veil) NÃO contam aqui** — contam só como Plan Cards. 12 cartas ≈ 70,4% de ter resposta na mão até o 2º turno.

### Mass Disruption (6)
Gastar 1 recurso para alterar o estado do jogo **globalmente**, quebrando a estratégia dos oponentes de forma coletiva. O critério é o **alcance global**, não a direção do efeito:

- **Wipes simétricos e assimétricos** — Blasphemous Act, Farewell, Vandalblast em overload.
- **Varreduras de não-criatura** — artefatos, encantamentos, cemitério em área.
- **Stax e taxação em massa** — Propaganda, Ghostly Prison, Winter Orb, Goad coletivo.
- **Proteção de campo total** — Teferi's Protection, Clever Concealment, Heroic Intervention.
  Protegem o seu tabuleiro inteiro **e** desmontam o turno de ataque ou o wipe adversário.
- **Fogs estratégicos.**

> ⚠️ **A fronteira é o alcance, não a direção.** Proteção **global** ("permanents you
> control", "any number of target permanents you control") é Mass Disruption. Proteção
> de **alvo único** (Snakeskin Veil, Zack Fair, Mithril Coat) **não é** — é Plan Card,
> e continua fora de Targeted Disruption, que exige neutralizar recurso do oponente.

> **Por que a categoria pode ser larga sem virar mascaramento:** a salvaguarda abaixo
> é um mecanismo separado. Marcar `wipe: true` no `deck.yaml` é o que garante o botão
> de pânico; a contagem de 6 mede alcance global, o flag mede reset real. Os dois juntos
> impedem que um deck cheio de proteção pareça ter interação que não tem.

> 🚨 **Salvaguarda obrigatória dos ≥2–3 wipes reais.** A categoria é larga e pode esconder a ausência de um botão de reset genuíno. Dentro dos 6 slots, **garanta ≥2–3 wipes reais** (varreduras de tabuleiro tipo Blasphemous Act / Farewell). Diversifique as 6 vagas: ≈2–3 wipes de criaturas, 1 de artefato/encantamento, 1 de cemitério, etc. Um deck com 6 "Mass Disruption" que são todos goad e fog não tem botão de pânico.

### Plan Cards (30) — a categoria residual
**Plan Card não é "carta que serve o plano". É "carta cuja *única* função estrutural é servir o plano".** É o que sobra depois que Land, Ramp, Card Advantage, Targeted e Mass levaram o que é deles — o "deck core" da CZ.

A distinção importa porque **ter eixo não concede categoria**. Uma carta de ramp que dispara landfall é `categoria: [Ramp]` com `eixo: [LANDFALL]`: ela serve o plano, e o eixo é quem diz isso. Marcar `Plan Card` junto com outra categoria é reivindicação deliberada de double-duty, sujeita ao critério da seção 7 e consumindo orçamento.

Todo deck precisa de **≥3 cartas marcadas `finisher: true`** — ver a salvaguarda na seção 6.

### Os três papéis: enabler, payoff, enhancer

**O papel é atributo do eixo, não da carta.** Ele responde *de que modo* aquele eixo serve o plano. Cada eixo declara um `papel` no `musa.md`/`deck.yaml`, e as cartas do eixo herdam. A única exceção é o comandante, que declara o próprio papel (ver adiante).

| Papel | O que é | Exemplos |
|---|---|---|
| **enabler** | faz o plano funcionar / fornece o insumo | encantamentos num deck de enchantress; criaturas descartáveis num aristocrats; recursão de cemitério; motores de token; remoção que abre caminho para a criatura conectar |
| **payoff** | é recompensado quando o plano dá certo | dreno/ganho de vida ao sacrificar criaturas; encantamentos que geram tesouro ou compra quando você dá cartas aos oponentes num grouphug; gatilhos de "sempre que um token entra" |
| **enhancer** | multiplica o efeito do plano sem contribuir com ele | Doubling Season (não cria token nem se beneficia de criar — dobra); token/counter doublers; Veyran duplicando gatilhos de mago; Splinter duplicando gatilhos de ninja; efeitos que aumentam o dano de um ataque que já passou |

Wincons **costumam** cair em payoff, mas não é regra.

> 🚨 **A armadilha do enhancer: multiplicar zero.** Enhancer sem enabler ativo é carta morta — dobrar nada continua sendo nada. É o único desequilíbrio entre papéis que a metodologia trata como erro e não como estilo, e é o que o validador cobra.

### O papel do comandante regula a redundância

O comandante é a única carta garantida: ele não é membro do plano, é a **premissa** dele. Por isso ele declara o próprio `papel` explicitamente, e esse papel é a lente de leitura do deck inteiro:

| Comandante | Leitura sugerida | Exemplo |
|---|---|---|
| **payoff** | o deck precisa de enablers; redundância de payoff é menos urgente | Yuriko — os ninjas conectam, ela paga |
| **enabler** | o deck precisa de payoffs fortes — que costumam ser caros, o que puxa curva e ramp | Kaalia — ela coloca o demônio em jogo; o demônio é o payoff |
| **enhancer** | o deck precisa de **o que** multiplicar; enhancer extra é a armadilha, não a solução | Isshin, Splinter |

O mesmo raciocínio vale por eixo: se o comandante ocupa um eixo, aquele efeito já está garantido na zona de comando e o eixo tolera menos cópias que a régua pede. Isso é **indicação de construção, não regra** — declare como desvio com o gatilho `comandante-no-eixo` (seção 9) se for usar.

---

## 4. Card Advantage líquido **vs** Velocity/Selection (categorias SEPARADAS)

Esta é uma distinção central. As duas coisas fazem trabalhos diferentes e contam separado:

| | **Card Advantage (líquido)** | **Card Velocity / Selection** |
|---|---|---|
| Definição | 1 carta → fica com ≥2 (ganho líquido no tamanho da mão) | filtra/repõe 1-por-1 (não infla a mão; baixa o custo de "ver mais cartas") |
| Conta na cota de 12? | **Sim** | **Não** |
| Exemplos | Wheel of Fortune, Phyrexian Arena, Night's Whisper, Divination, Impulse Draw, "Ring tempts you" | Ponder, Brainstorm, Preordain, Serum Visions, Opt, Thrill of Possibility, Reckless Impulse, Cartouche of Knowledge |
| Exclusões da CZ | — | Mind Stone, Sensei's Divining Top, Teferi's Ageless Insight, Faithless Looting, Sylvan Library (salvo pagando vida) |

**Smootheners (BDD)** são a manifestação prática de Velocity: cantrips e filtros baratos (1–2 manas) + pedras de mana "entediantes" de custo 2 que "lubrificam a máquina" e garantem land drops + mãos medianas. Tese da quebra de Azula: **fluidez estatística consistente supera poder bruto isolado** de cartas caras.

**Por que separar:** dá ao construtor o vocabulário para diagnosticar se o deck está "comprando pouco" (falta Card Advantage real) ou "vendo pouco" (falta Velocity) — problemas diferentes. Decks como Lyse Hext (43 cantrips em 56 não-mana, 76%) e Azula vivem de **velocity**, não de advantage — e isso **só funciona** acoplado a um motor de payoff específico (Prowess, copiar mágicas em combate). A CZ não publica cota fixa de Velocity; o volume é função da estratégia.

---

## 5. Régua de cópias por horizonte temporal

A ferramenta de diagnóstico para "tenho cópias suficientes deste efeito?". Aproxima a probabilidade hipergeométrica de ver ≥1 cópia até determinado turno.

### Régua principal (DEFAULT): 12 / 8 / 5–6

| Janela | Cópias necessárias | Objetivo temporal | Equivalente no micro-deck |
|---|---|---|---|
| Mão inicial / early (turnos 1–3) | **12** | comprar o efeito até o T1–3 | ~4 |
| Mid-game (até o turno ~6) | **8** | comprar de forma estável até o T6 | ~2–3 |
| Late game (até o turno ~10) | **5–6** | comprar com segurança até o T10 | ~1–2 |

Esta régua **pressupõe** que o deck inclua compra extra consistente e barata no início (Smootheners/Velocity — seção 4). Sem isso, as cotas sobem.

### Variante condicional por turno-alvo: 11 / 9 / 6 / 11

> **Só use esta variante quando o usuário declarar um turno-alvo crítico específico.** Na ausência dessa declaração, a régua principal é a que vale.

Formulação alternativa do mesmo princípio, calibrada por turnos específicos (BDD, "Savior Template"):

| Garantia desejada | Cópias | Pressuposto |
|---|---|---|
| ≥1 ramp/rocha até o **turno 2** na mão | **11** | "Garantia de Turno 2" — comandantes agressivos/exigentes |
| ≥1 cópia de um tipo de carta até o **turno 5** | **9** | "Garantia de Turno 5" (= "Regra de Ouro do 9": agrupar ~9 cópias de cada função crítica) |
| ≥1 interação na mão até o **turno 8** (Interação Única) | **6** | ~15 cartas vistas até lá |
| ≥2 respostas na mão até o **turno 8** (Interação Dupla) | **11** | decks que protegem combos vulneráveis ou jogam metas densos |

> **Quando usar qual.** Use **12/8/5–6 por padrão** (mais simples, ponto de partida geral). Use a variante **11/9/6/11** quando o jogador declara um **turno-alvo crítico específico** (ex.: turno 2 obrigatório para o comandante, turno 8 obrigatório para dupla proteção). Os números são próximos mas não idênticos — vêm de vídeos diferentes com pressupostos de turno/compra distintos; nenhum substitui o outro.

### O comandante dentro de um eixo

O comandante não é uma cópia — é uma **constante**. Ele começa toda partida acessível na zona de comando, então um eixo que o contém já tem o efeito garantido de um jeito que nenhuma quantidade de cópias no baralho reproduz. Isso é a versão numérica de "o comandante regula a redundância" (seção 3): **eixo com o comandante tolera menos cópias que a régua pede**.

Isto é **indicação de construção, não regra** — e nunca aritmética automática. O validador sinaliza a condição e sugere o gatilho `comandante-no-eixo` (seção 9); quem declara o alvo menor é você, no bloco `calibracao`. Desviar por sabor do deck é legítimo; a metodologia só exige que o desvio seja consciente.

### A Armadilha das 4 cópias
Com apenas 4 cópias de um efeito, a matemática exige cavar em média **25 cartas** para achar uma — vendo-a até o turno 4 em apenas ~50% das partidas. "Estatisticamente, 4 cópias equivale a jogar com nenhuma." Por isso a redundância funcional (cartas diferentes que cumprem a mesma função) é obrigatória, não opcional.

### Base hipergeométrica (validar em calculadora antes de afirmar números)
Use calculadoras hipergeométricas (Aetherhub, Salubrious Snail) em vez de instinto — ambas as escolas pregam isso. Valores citados pelas fontes, a confirmar antes de virar afirmação: 38 terrenos = 54,8% de ≥3 e 82,8% de ≥2 na mão de 7; 10 ramps ≈ 54% de ≥1 na abertura; 12 Targeted ≈ 70,4% até o T2.

---

## 6. Eixos + blueprints dos 6 comandantes

**O eixo é a subdivisão do plano** — "uma coisa que este deck precisa fazer repetidamente" para executar a Musa. Cada eixo tem `id`, `papel` (seção 3), `janela` (a régua da seção 5) e `query` Scryfall (que permite o teste de viabilidade e a varredura de set novo). O plano nunca é um saco genérico: sem eixos nomeados, cai-se na armadilha do Krenko — 10 "lords" de +1/+1 idênticos e zero finishers.

> O termo **sub-rótulo** foi aposentado. Ele era uma quarta camada de classificação que na prática já tinha sido absorvida pelo eixo. Nomes descritivos que não merecem virar eixo (o "Eco" do splinter) continuam existindo como prosa no `musa.md` — como observação, não como exigência de processo.

**Teto de 5–6 eixos**, e ele não é arbitrário: eixo que não sobrevive sozinho não é eixo.

### Matriz de sobreposição (a trava do eixo-lista)

Uma carta pode pertencer a mais de um eixo (seção 7). O risco disso é acreditar que se tem dois motores quando se tem um: se dois eixos compartilham a maior parte das cartas, eles falham juntos, e a redundância que os números prometem não existe. O validador imprime a interseção entre cada par de eixos; **sobreposição alta é a pergunta "esses dois eixos são o mesmo eixo com dois nomes?"**.

Precedente real: no splinter, o eixo ECO tinha 10 cartas contra régua de 8 — mas 6 delas também eram ABRIDOR. Virou observação em prosa, e as cartas entraram do mesmo jeito.

### 🚨 Salvaguarda dos finishers: `finisher: true`

`papel: payoff` é largo e pode esconder a ausência de um fecho real — um dreno que ganha 2 de vida é payoff e não termina jogo nenhum. É o mesmo defeito que Mass Disruption tem, e a solução é a mesma:

- **`finisher: true` por carta**, espelhando `wipe: true`. O validador cobra **≥3**.
- As cartas marcadas devem ser **as mesmas nomeadas no "estado de mesa vitorioso" do `musa.md`**. Se você marcou três finishers e nenhuma aparece na descrição do board que ganha, uma das duas coisas está mentindo.
- **Quantidade e fecho são medidos por instrumentos diferentes:** a régua do eixo mede *quantas cópias*; a flag mede *se fecha jogo de verdade*. Se você não consegue nomear suas finishers, o deck não tem teto.

**Tabela por arquétipo (mecânica da v1; cartas a validar em Scryfall) — leia como sugestão de eixos e papéis:**

| Arquétipo (Musa) | Eixos sugeridos | Distribuição típica |
|---|---|---|
| Spellslinger storm | Spell Copy / Cost Reducer / Damage Trigger / Finisher (X-spell) | 3 / 2 / 2 / 3 |
| Goblins | Goblin Generator / Anthem / Sac Outlet / Finisher | 3 / 2 / 2 / 3 |
| Tokens aggro | Token Generator / Anthem / Sac Outlet / Finisher | 3 / 2 / 2 / 3 |
| Lifegain drain | Lifelink Creature / Lifegain Enchantment / Drain Trigger / Finisher | 3 / 2 / 2 / 3 |
| Voltron | Equipamento / Aura / +1/+1 Counters / Proteção da ameaça | 3 / 2 / 2 / 3 |
| Reanimator | Big Creature (alvo) / Discard Outlet / Reanimation Spell / Finisher | 3 / 2 / 3 / 2 |
| Combo | Peça do Combo / Tutor / Protection / Backup Win Con | 3 / 3 / 2 / 2 |

### Os 6 blueprints do documento-mestre (padrões de pensamento reaplicáveis)

Cada blueprint é um conjunto de **eixos reaplicáveis**, não uma decklist. O padrão transversal do BDD: (1) ler a carta e achar seu **problema estrutural**; (2) solução que **subverte** a fraqueza; (3) definir **motor** e **plano A**; (4) **pilotagem** rígida com timing e proteção segurada; (5) catalogar **armadilhas**.

**Lyse Hext (Azorius) — Prowess "glass cannon".** Problema: Voltron clássico esgota recursos se a criatura morre. Solução: mágicas baratíssimas com cantrip obrigatório (cada uma dispara Prowess sem reduzir a mão). Eixos: Cantrip-Prowess / Redução de custo / Limiar de Double Strike / Rebound (proteção que volta de graça). Proporções: 34 terrenos, 9 rocks, 43 cantrips. Nunca proteger proativamente; "player removal" como única remoção.

**Fire Lord Zuko (Mardu) — queima em combate, "glass cannon".** Problema: mana de combate (Firebending) some no fim do combate. Solução: quase só instantâneas/Flash para gastar o mana na hora; exílio/Impulse Draw acumula +1/+1. Eixos: Motor de exílio / Impulse Draw / Dobrador de **poder** (não de dano físico) / Copiador / Feitiço X de dano. Proporções: 37 terrenos (39 c/ MDFCs), zero remoção deliberada. Armadilha: dobradores de dano físico/Double Strike que ignoram a mana de Firebending.

**Sauron, the Dark Lord (Grixis) — spellslinger.** Problema: listas tribais LOTR são lentas. Solução: spell-heavy; cemitério como extensão da mão (Flashback/Jump Start/Madness) para neutralizar o descarte forçado de "Ring tempts you". Eixos: Card Draw / Spell Copy / Amass Speed / Fling (vetor terminal) / Single Target Removal / Cost Reducer / GY Recursion / Ring Tempt. Proporções: 38 terrenos, 8 criaturas vs 39 feitiços/instantâneas. Pilotagem: "Protect the Ammo, not the Queen" — segurar counters para proteger o token no turno do arremesso.

**Fire Lord Azula (Grixis) — combo na pilha, Bracket 4.** Problema: Voltron impossível em B4. Solução: combo na pilha explorando que Azula copia mágicas no ataque. Eixos: Smoothener / Loop de mana / Tutor duplo / Proteção reativa guardada / Finisher (Comet Storm). Proporções: 33 físicos / 36 c/ MDFCs, 42 instantâneas. Pilotagem: manter 5 mín / 7–9 ideal de mana aberto; nunca descer Azula sem reativa guardada.

**Golbez, Crystal Collector (Dimir) — combo de dreno telegrafado, Bracket 2.** Problema: precisava de criatura cujo poder escale com o cemitério em todas as zonas. Eixos: Surveil Engine / Gerador de artefatos/tesouros / Moedor grande / End-Step Trigger / Counter-proteção. Proporções: 18 card draw (densidade extrema), "very removal light", 3 MDFCs. Armadilhas: "Gatilho Obrigatório" (não soltar a peça no cemitério cedo); "Armadilha dos Oito Exatos" (mirar 9+ artefatos, não 8). Transparência radical em B2.

**Henzie "Toolbox" Torre — "Hendrazi", combo modular, Bracket 3/4.** Problema: Blitz só vale para criaturas MV 4+. Solução: Henzie vira **acelerador** das peças de combo de custo 4+ (desconto + haste); combos infinitos modulares. Eixos: Dork de 1 / Compra **proativa** (não reativa) / Tutor / Peça-de-loop interseccional / Sac outlet em artefato (resiste a wraths) / Finisher (pings). Proporções: 10 remoção, 10 draw proativa, 6+ tutores, 4–5 wincons, 38 terrenos. "Regra Dourada": Henzie no T2, nunca T3.

---

## 7. Regra de cômputo na lista final

**Uma carta conta em todas as categorias que ela realmente cumpre.** É assim que a CZ chega a 108 num deck de 100: o próprio episódio cita Agadeem's Awakening (terreno + mágica), landcycling (terreno + ramp) e Vandalblast (pontual + varredura). `categoria` é uma **lista**, com a função principal no índice 0.

> ⚠️ Isto **reverte** a regra da v3 ("cada carta em uma categoria só"). A razão da v3 era boa — anti-mascaramento — e está registrada em `docs/adr/0001-contagem-multi-categoria.md` junto com os mecanismos que a substituem. Não "conserte" isto de volta sem ler o ADR.

**Critério de admissão da categoria secundária:** o segundo uso precisa ser **acessível numa partida típica**, sem condição rara nem custo proibitivo. Se você precisa de três linhas para explicar quando a carta faz a segunda coisa, ela não faz.

**As três travas que substituem a regra antiga:**

1. **Contagem principal vs. efetiva.** A principal conta só o índice 0; a efetiva conta a lista inteira. A referência 38/10/12/12/6/30 é comparada com a efetiva — a principal existe para responder *"e se eu contar só o papel primário?"*, que é o diagnóstico que expõe deck inflado.
2. **Orçamento de double-duty = 8.** O excedente do template (108 − 100) é a quantidade de cartas dobradas que ele já pressupõe. Saldo muito acima de 8 não é double-duty, é meta batida no relatório e não na mesa.
3. **Categoria sustentada por secundárias é sinalizada.** Os números da metodologia são hipergeométricos: "12 Targeted ≈ 70,4% até o T2" pressupõe 12 cartas que você lançaria como remoção. Um terreno que vira remoção por 5 manas no late soma 1 na coluna sem sustentar a probabilidade — por isso o relatório mostra quando uma categoria só fecha graças ao segundo uso.

**Eixo também é lista**, pela mesma lógica e sem o problema hipergeométrico: se a carta genuinamente faz as duas coisas do plano, comprá-la satisfaz as duas réguas ao mesmo tempo. A trava aqui é outra — a **matriz de sobreposição** (seção 6): dois eixos que compartilham as mesmas cartas não são dois motores, são um motor contado duas vezes.

**MDFCs** deixam de ser exceção: contam nas duas faces que forem reais (`[Land, Card Advantage]`, `[Land, Targeted Disruption]`), sujeitas ao mesmo critério de admissão.

**Como o BDD pratica:** em Meren, ramp e interação emergem todos via tipos de criatura — cada carta entra numa cota só, mas a tipagem dupla alimenta a recursão como efeito colateral. Em Zuko, Big Score conta como draw; o "bônus" é gerar Treasures. Em Golbez, Collector's Vault conta como ramp; o "bônus" é contar para o limiar de 8+ artefatos.

---

## 8. Calibração de terrenos

**O default é 38.** Os outros dois pontos são desvios com gatilho, não alternativas de igual peso:

- **38 (ponto prático — ambas as escolas).** Base obrigatória para praticamente todos os decks; reduzível só após playtest/justificativa. Garante descida de terreno até o T4 em >80% das partidas. "Coma seus vegetais": o pior erro é cortar terrenos por ganância estética — a maioria dos decks não-funcionais falha por falta de terrenos.
- **42–43 (ideal matemático — ambas, via Frank Karsten).** Garantia probabilística robusta de comprar 3 terrenos na mão de 7 (ponto de partida puro, sem ramp). Com 42, o turno 5 chega com média de 5.1 terrenos vistos.
- **Exceções para baixo (especialidade do BDD).** Abaixo de 38 quando a curva justifica: Lyse Hext = 34 (curva ultrabaixa); Azula = 33 físicos / 36 c/ MDFCs; Zuko = 37 / 39 c/ MDFCs. 32 é "matematicamente ultrajante" / Luck Maxing.

**Como aplicar:** comece em **38**. Suba rumo a **42–43** se o deck for pesado em curva alta, multi-cor sem ramp, ou sensível a mana screw. Desça **abaixo de 38** só com justificativa explícita (curva muito baixa + Smootheners densos + ramp barato).

**Regra de substituição: −1 terreno para cada 2–3 fontes de ramp/draw de custo muito baixo.** Ressalva crítica: **o ramp pressupõe o land drop**. Ramp sem terreno natural vira "terreno caro e lento" — não substitui o terreno, apenas o complementa. Por isso a substituição é conservadora (−1 a cada 2–3 fontes, não a cada 1).

**Rituais de mana de uso único NÃO entram nessa conta** — não são ramp estável (ver seção 3).

---

## 9. Catálogo de gatilhos de desvio

Os números deste arquivo são **base, não lei**. A própria CZ diz as duas coisas: *"to break the rules, you must first know the rules"* e *"build your deck according to this template first. Then, after playing it, adjust the parts where you feel 'I don't have enough lands' or 'I want more card draw'."* Ou seja: para a fonte, a origem legítima do desvio é o **playtest**, não a dedução na hora da montagem.

O que transforma um desvio em decisão é o **gatilho declarado**. Ele vive no bloco `calibracao` do `deck.yaml` (ver `persistence.md`), com `alvo`, `gatilho` e `detalhe`:

```yaml
calibracao:
  Ramp:
    alvo: 7
    gatilho: curva-baixa
    detalhe: comandante de 3 + desconto de ninjutsu do Silver-Fur Master
```

**Desvio com gatilho declarado é decisão e sai do ruído do relatório. Desvio sem gatilho é acidente — e é a única coisa que o validador precisa cobrar.**

### O catálogo

| Gatilho | Efeito típico | Procedência |
|---|---|---|
| `comandante-caro` | Ramp 10 → 12 | CZ 658 (confirmado) |
| `curva-baixa` | menos ramp; lands < 38 | BDD |
| `smootheners-densos` | lands < 38 (Lyse 34, Azula 33) | BDD |
| `mdfc-na-base` | menos terrenos físicos | CZ 658 |
| `comandante-no-eixo` | menos cópias naquele eixo (seção 5) | derivado — repo |
| `comandante-enhancer` | menos enhancers, mais enablers (seção 3) | CZ 658 |
| `baixo-poder-individual` | Card Advantage > 12 | skill v3, seção 3 |
| `meta-agressivo` | Mass Disruption > 6 | CZ 658 — **NÃO VERIFICADO** |
| `empirico` | qualquer alvo, após playtest | CZ 658 (confirmado) |

> ⚠️ **`meta-agressivo` está marcado como não verificado.** A afirmação de origem é que decks com até ~10 mass disruption funcionam. Não foi possível confirmá-la nas transcrições/resumos acessíveis do episódio. Use o gatilho, mas **não cite o número como metodologia** até alguém reassistir o trecho — regra inviolável do topo deste arquivo.

**`empirico` é o curinga**, e o mais fiel à fonte: existe para o caso em que você jogou e sentiu. Exige `detalhe` contando o que aconteceu na mesa.

### Como o catálogo cresce

Desvio que não encaixa em nenhum gatilho nomeado entra como `empirico` + `detalhe`. Quando o **mesmo padrão** reaparece em dois ou três decks, ele é promovido a gatilho nomeado com procedência `repo`. Assim o catálogo cresce a partir da prática, e continua sendo possível distinguir o que veio das fontes do que foi descoberto jogando.
