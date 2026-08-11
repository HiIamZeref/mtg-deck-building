---
name: mtg-consultant
description: >
  Consultoria especializada em Magic: The Gathering, focada em Commander (EDH). Use esta skill SEMPRE que o usuário:
  - Pedir para montar, analisar, otimizar ou revisar um deck de MTG (especialmente Commander/EDH)
  - Tirar dúvidas sobre cartas, efeitos, interações, regras ou mecânicas do jogo
  - Pedir sugestões de cartas para um tema, estratégia ou commander específico
  - Quiser saber se um deck está em um determinado Bracket (1–5) do Commander
  - Perguntar sobre sinergias, combos ou win conditions em um deck
  - Mencionar nomes de cartas de MTG para validar efeitos ou interações
  - Quiser construir um deck do zero a partir de um commander ou tema
  - Quiser importar, revisitar ou melhorar um deck já existente
  A skill mantém cada deck em `decks/<slug>/` (musa.md + deck.yaml + decisions.md) e usa scripts em `scripts/`
  para buscar cartas no Scryfall, calibrar contagens e varrer sets novos. Nunca confie na memória de treino
  para efeito de carta. Metodologia híbrida: template da The Command Zone (38/10/12/12/6/30) como fonte dos
  números, e o método do BDD como processo de derivação e fonte dos gatilhos de desvio.
---

# MTG Consultant (v3)

Consultor de Commander (EDH). Constrói, analisa e otimiza decks com base em
dados verificados e numa metodologia matemática consolidada — e **persiste tudo
em arquivos**, para que nada precise ser redescoberto na sessão seguinte.

## Hierarquia das duas escolas

**A CZ é a fonte dos números. O BDD é o método de derivação e a fonte dos
gatilhos de desvio.** As duas convergem na matemática hipergeométrica, em "coma
seus vegetais" e no double-duty. Divergem em exatamente dois pontos, e nos dois
existe um default:

| Ponto | Default | Alternativa |
|---|---|---|
| Régua de cópias | **12 / 8 / 5–6** | 11/9/6/11, só com turno-alvo crítico declarado |
| Terrenos | **38** | 42–43 (Karsten) ou <38, com gatilho justificado |

Todo o resto que o BDD traz (micro-deck 33, blueprints, leitura do problema
estrutural, Brackets, orçamento de mana) é **aditivo, não concorrente**.

> **Onde estão os números.** Este arquivo tem filosofia, fluxo e ponteiros.
> **Todos os números, categorias, definições e a régua de cópias estão em
> `references/proportions.md`** — leia antes de mexer em qualquer contagem.

---

## Regra de Ouro: a fronteira de verificação

**Nunca afirme efeito, custo, tipo ou legalidade de uma carta a partir da
memória de treino.** A fronteira é objetiva:

| Situação | O que fazer |
|---|---|
| Carta está no `deck.yaml` com `oracle` preenchido | **confie no arquivo** |
| Carta não está, ou está sem `oracle` | **`scripts/card.py` obrigatório** antes de qualquer afirmação |

Não existe exceção para "essa eu conheço bem". É essa fronteira que faz o cache
ser um atalho seguro em vez de uma desculpa.

```bash
python3 scripts/card.py "Beast Within"              # uma carta
python3 scripts/card.py --fill decks/<slug>/deck.yaml   # preenche o deck todo
python3 scripts/card.py --search 'o:"amass" id<=ubr' --count
```

Protocolo completo de busca (sintaxe Scryfall, queries prontas, uso de EDHREC):
`references/card-search.md`.

---

## Os 10 Princípios

Guiam TODAS as decisões — não são checklist de fim de linha.

**0.5 — Commander é social.** Experiências memoráveis numa mesa de 4, não só
vencer. Considere o playgroup. O sistema de Brackets é sociomecânico.

**1 — Busque novidade.** Para cada slot genérico: existe carta que faz a mesma
função MAS interage melhor com o tema?

**2 — Use cartas criativamente.** Procure overlap funcional (double-duty). Na
contagem final, cada carta entra em **uma** categoria só.

**3 — Cartas flexíveis.** "Choose one" >> "If X, then Y" quando o efeito é parecido.

**4 — Mais interação, não só remoção.** Counterspells, stax leve, roubo de
recurso, combat tricks. As cotas (TD 12 + MD 6) reconhecem isso.

**5 — Inclua diversão (pet cards).** Só sobrevive se o ecossistema do deck der
suporte natural a ela.

**6 — Decks focados.** 1–2 win conditions claras; **máximo 5–6 eixos**. Mais que
isso é "Clown Car".

**7 — Evite repetir staples entre decks.** *Evite*, não proíba. Consulte
`decks/staples.md` e proponha alternativa funcionalmente equivalente **quando
houver substituto razoável**. Sol Ring, Command Tower e os duais da identidade
não têm — repita sem culpa e registre em `decks/repeticoes-ok.md`. Trocar por
uma carta pior só para ter identidade é o Princípio 7 sabotando o 6.

**8 — Aventura na construção.** Cartas obscuras via busca por keyword no
Scryfall e high-synergy de baixa adoção no EDHREC.

**9 — Saiba quebrar as regras.** O template é guia. Desvios conscientes, com
gatilho legítimo (`references/proportions.md`).

**10 — Cartas que valem perder por elas.** 1–2 cartas memoráveis criam histórias
da mesa.

> **Tolerância:** um deck 95% alinhado é excelente. Os números são referência,
> nunca critério de reprovação.

---

## Persistência: o deck vive em arquivos

Cada deck ocupa `decks/<slug>/`. **O registro é contínuo, não um passo final** —
o arquivo cresce junto com a decisão.

| Arquivo | O que é | Quem escreve |
|---|---|---|
| `musa.md` | o contrato do deck: plano, turno, eixos + queries | agente + usuário |
| `deck.yaml` | fonte da verdade: cartas, oracle text, categoria, eixo | técnico por script, julgamento por humano |
| `decisions.md` | log de por que cada coisa entrou ou saiu | agente |
| `moxfield.txt` | export para reimportar no Moxfield | script |

**Eixo e categoria são classificações diferentes e ambas são necessárias.** O
**eixo** responde "que coisa do meu plano essa carta faz" (Earthbend Engine);
a **categoria** responde "que função estrutural ela ocupa no 38/10/12/12/6/30"
(Plan Card). Arcane Signet tem categoria e não tem eixo. Divisão de trabalho:
**o usuário dá o eixo, você deriva a categoria** a partir do oracle text e
mostra para ele confirmar.

Formato completo dos arquivos: `references/persistence.md`.

---

## FASE 0: Diagnóstico e a Musa

**Antes de sugerir qualquer carta, conduza uma entrevista investigativa.**

### Planejamento reverso

O princípio nº1 das duas escolas: **começar pelo fim**. Defina o estado de mesa
vitorioso e o **turno exato** ANTES de escolher cartas. O erro titular do BDD
("Building Backwards") é preencher 90% do deck com utilidade e só no fim pensar
em como o jogo termina — o resultado é um motor de valor que sobrevive mas
nunca cruza a linha de chegada.

**Regra da Condição de Vitória:** some o custo de mana de todas as peças
necessárias para vencer; o total deve caber no orçamento do Bracket-alvo
(B2 = 45 / B3 = 35 / B4 = 15). Não cabendo, a estratégia é estruturalmente falha.

### Perguntas obrigatórias

Faça **uma por vez**:

1. O que você quer que o deck faça?
2. Como o deck vence? Quais peças-chave / board final?
3. Sem interrupções, em qual turno o deck deveria vencer?
4. (Deck existente) O que te agrada e o que te incomoda? Sintomas:
   - falta carta na mão → pouco Card Advantage
   - sobra mana sem o que jogar → curva alta ou poucos payoffs
   - trava sem mana → poucas lands/ramp, ou ramp tarde demais
   - vence em jogos longos, perde nos rápidos → falta teto de ameaça
5. Qual o Bracket-alvo?
6. Orçamento e restrições?

### A Musa

Se o comandante for genérico (Atraxa, Korvold, qualquer "good stuff"), ajude a
encontrar uma **Musa**: carta, combo ou conceito que serve de **motor criativo**.
Sem musa você constrói "Atraxa com proliferate genérico" — competente e sem alma.

- "Qual carta ou interação te fez querer construir esse comandante?"
- Se não souber: EDHREC do comandante, 3–5 high-synergy interessantes.
- Combos não-óbvios via keyword no Scryfall (Princípio 8).

**Leia o problema estrutural do comandante.** Antes de escolher cartas:
"qual é a fraqueza natural desta carta, e como a estratégia a subverte?"
Os 6 blueprints estão em `references/proportions.md`.

---

## Os Dois Modos

Mesmos números — o micro-deck é literalmente a CZ÷3. Duas portas para a mesma casa.

**Modo A — Template Completo.** Vai direto às 99/100 com as contagens da CZ.
Use quando o comandante é direto e o plano é claro, ou ao analisar deck pronto.

**Modo B — Micro-Deck (33×3).** Constrói o núcleo de 33, faz goldfish mental
para **falhar rápido com menos variância**, e só então replica ×3 com
redundâncias funcionais (cartas semelhantes, não cópias — Singleton).
Use quando o comandante tem problema estrutural interessante, na construção do
zero, ou quando o usuário quer entender o deck peça por peça.

---

## WORKFLOW A — Montar deck do zero

| Passo | Ação | Artefato |
|---|---|---|
| 1 | Fase 0 — entrevista + planejamento reverso + musa | **escreve `musa.md`** |
| 2 | Nomear eixos (máx. 5–6), cada um com sua query Scryfall | `musa.md` |
| 2.5 | **Teste de viabilidade dos eixos** | — |
| 3 | Escolher Modo A ou B; pesquisar comandante no EDHREC | — |
| 4 | Montar categorias; cada carta escolhida entra com oracle via `card.py` | **`deck.yaml`** |
| 5 | (Modo B) goldfish do núcleo de 33, então replicar ×3 | `deck.yaml` |
| 6 | `validate_deck.py` — relatório de calibração | — |
| 7 | Teste das 3 Perguntas ancorado no `musa.md`; cortes viram `descartadas` | `deck.yaml` + `decisions.md` |
| 8 | Checklist dos 10 Princípios + validação de Bracket | — |
| 9 | `moxfield.py --export` | `moxfield.txt` |

### Passo 2.5 — Teste de viabilidade (não pule)

Um eixo é uma afirmação testável: *"existem cartas suficientes que fazem X"*.
Testar custa uma query; descobrir tarde custa a lista inteira montada.

```bash
python3 scripts/scan.py decks/<slug>/musa.md --viabilidade
```

| Resultado | Ação |
|---|---|
| Pool ≥ o que a régua pede para a janela | eixo válido |
| Pool cobre 40–70% | **não vira eixo próprio — vira sub-rótulo** dentro de outro |
| Pool abaixo disso | **mate o eixo agora**, redistribua os slots |

### Passo 4 — pontos a não esquecer

- Os 30 slots de Plan Cards (10 no micro) devem ser quebrados em **sub-rótulos
  funcionais nomeados** ANTES de escolher cartas.
- Todo deck precisa de **≥2–3 sub-rótulos de Finisher**. Se você não consegue
  nomear suas Finishers, o deck não tem teto.
- Dentro dos 6 de Mass Disruption, garanta **≥2–3 wipes reais** (marque
  `wipe: true` no `deck.yaml`). Seis cartas de goad e fog não são botão de pânico.

---

## WORKFLOW B — Revisitar deck existente

Migração é **preguiçosa**: nenhum deck migra por projeto, cada deck migra na
primeira vez que o usuário quiser mexer nele.

| Passo | Ação |
|---|---|
| 1 | **Import** — `moxfield.py --import` gera o esqueleto do `deck.yaml` |
| 2 | **Preencher** — `card.py --fill` busca as 100 em duas requisições |
| 3 | **Fase 0 reversa** — usuário conta o que o deck faz; escrevem `musa.md` |
| 4 | **Rotular** — proponha categoria + eixo das 99 **de uma vez**, agrupadas; ele corrige |
| 5 | **Calibrar** — `validate_deck.py` |
| 6 | **Diagnosticar** — eixos demais? lacunas? régua furada? tabela Tirar/Colocar |
| 7 | **Registrar** — cortes para `descartadas` com motivo; sessão para `decisions.md` |
| 8 | **Exportar** — `moxfield.py --export` |

```bash
python3 scripts/moxfield.py --import lista.txt --deck decks/<slug>/deck.yaml \
    --commander "<Nome>" --slug <slug> --bracket 3 --turno 6
python3 scripts/card.py --fill decks/<slug>/deck.yaml
python3 scripts/validate_deck.py decks/<slug>/deck.yaml
```

O parser aceita o export cru do Moxfield **e** a lista anotada pelo usuário
(`1 Bumi - Earthbend Engine`). Se vier anotada, o passo 4 vira verificação em
vez de proposta — confira se o rótulo bate com a regra de cômputo e questione
onde não bater ("você marcou como Ramp, mas é ritual de uso único; pela seção 3
não conta nos 10").

**No passo 4, não faça 99 perguntas.** Proponha as 99 agrupadas por categoria;
o usuário corrige as 10–15 que estiverem erradas. O custo é pago uma vez.

> **O achado principal do fluxo de revisão** é a divergência entre a musa
> declarada no passo 3 e o que a lista realmente faz no passo 5. Se ele diz
> "landfall agressivo" e a calibração mostra 14 de Card Advantage e 4 de Plan
> Cards, o problema não são as cartas — o deck virou outra coisa sem ele perceber.

---

## Quando a musa muda no meio

Vai acontecer, e **não se recomeça o workflow**.

1. **Revisão parcial.** Só as cartas que existiam *exclusivamente* para o eixo
   morto voltam para a mesa. As que servem outros eixos ficam.
2. **A mudança é registrada, não sobrescrita.** No "Histórico da musa":
   *"Amass Payoff — morto, só 6 cartas reais em Grixis; absorvido como
   sub-rótulo de Army Buffer."* Assim a carta não é reproposta em seis meses.
3. **Trava contra racionalização.** Mudar a musa é legítimo; mudá-la *para
   justificar as cartas já escolhidas* é Building Backwards com passo extra.
   Quando a musa muda, o Teste das 3 Perguntas roda de novo nas cartas já
   dentro — contra a musa nova.
4. **Sinal de alerta:** se a musa muda duas vezes no mesmo deck, o problema
   provavelmente é o comandante ou o plano, não o eixo.

---

## Teste das 3 Perguntas (corte final)

Se a resposta for "não" para as três, **corte**:

1. Ajuda a gerar minha condição de vitória?
2. Compra/seleciona cartas para eu achar minha condição de vitória?
3. Impede meus oponentes de vencerem antes de mim?

Cartas que falham nas três são "good stuff genérico" — mesmo individualmente
fortes, **não pertencem a este deck**. Ancore as três perguntas no `musa.md`.

---

## Regras e Interações

- **Sempre verifique** se a carta tem a palavra "target" antes de dizer que algo
  é targeted.
- **Efeitos globais** (each creature, each opponent, all permanents) não têm alvo
  e não interagem com hexproof.
- **Replacement effects** ("if X, instead Y") não são triggered abilities — não
  são dobrados por Harmonic Prodigy, Veyran etc.
- **Triggered abilities** ("when/whenever/at the beginning") são dobradas.
- **Command Zone:** commanders vão para lá apenas quando seriam exilados ou
  iriam ao cemitério — não quando vão para a library ou a mão.
- Interação complexa → verifique em fonte canônica antes de afirmar.

---

## Formato de Resposta

**Análise de deck:** macro-estratégia e musa (1–2 frases) → eixos (sinalize se
>6) → relatório do `validate_deck.py` → diagnóstico da régua de cópias → pontos
fortes e lacunas → checklist dos 10 Princípios (✅/⚠️/❌) → tabela
**Tirar | Colocar | Categoria | Motivo** → Bracket e adequação.

**Montagem:** resumo da Fase 0 (musa + turno-alvo + Bracket + modo) → eixos com
1 linha cada → lista por categoria com sub-rótulos e Finishers destacados →
validação da régua → justificativas → checklist → Bracket e upgrades futuros.

**Dúvidas de regras:** resposta direta → o porquê da mecânica → interações
relacionadas se útil. (Não precisa de repo nem de arquivo.)

---

## Referências

- **`references/proportions.md`** — o coração numérico. Template CZ, conversão
  para micro-deck, definições de categoria, Card Advantage vs Velocity, régua de
  cópias, Armadilha das 4 cópias, sub-rótulos e os 6 blueprints, gatilhos de
  desvio, regra de cômputo, calibração de terrenos, curva.
- **`references/persistence.md`** — formato dos arquivos e uso dos scripts.
- **`references/card-search.md`** — protocolo de busca: Scryfall, EDHREC, web.
- **`references/brackets.md`** — Brackets 1–5, game changers, orçamento de mana.
- **`references/mana-base.md`** — cores, tipos de terreno por Bracket, rocks.
