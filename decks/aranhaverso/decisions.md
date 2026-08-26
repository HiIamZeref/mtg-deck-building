# Log de decisões — Aranhaverso (Cosmic Spider-Man)

## Sessão 2026-08-26 — migração e revisão 1 (diagnóstico)

**Fluxo:** Workflow B (deck existente). Lista anotada pelo Felipe importada,
100 oracle texts verificados no Scryfall, categorias derivadas e confirmadas.

### Resolução de nomes de flavor

Duas cartas na lista estavam pelo *flavor name*. Scryfall resolveu:

| Como veio | Carta real | Set |
|---|---|---|
| Earth's Mightiest Emblem | Arcane Signet | SLD (Secret Lair Marvel) |
| Master Weaver, Web Protector | Arasta of the Endless Web | MAR (Marvel Universe) |

Isso fixou a fronteira de flavor do deck: `spm` / `spe` / `pspm` / `mar` /
`msh` / `msc` / Secret Lair Marvel.

### Parâmetros confirmados pelo Felipe

- Bracket-alvo: **3**
- Escopo de flavor: **Marvel inteiro, priorizando Homem-Aranha** — `msh`/`msc`
  só onde não existe alternativa Spider-Man
- Terras "Town" de Final Fantasy: **substituir** por duais Marvel
- Orçamento: sem teto rígido

### Calibração inicial

| Categoria | Deck | Ref. | Δ |
|---|---|---|---|
| Land | 40 | 38 | +2 |
| Ramp | 7 | 10 | −3 |
| **Card Advantage** | **2** | 12 | **−10** |
| Targeted Disruption | 10 | 12 | −2 |
| Mass Disruption | 4 | 6 | −2 |
| Plan Card | 36 | 30 | +6 |

### Os quatro achados

**1. Card Advantage = 2.** `Deadly Dispute` e `Hunter's Insight`. Ponder,
Frantic Search e Romantic Rendezvous são Velocity (net 0 na mão), não contam
nos 12 — `proportions.md` seção 4. O comandante é Enhancer puro: não gera board
nem compra. Lacuna nº 1 do deck.

**2. Divergência entre a musa declarada e a lista.** O Felipe descreveu o deck
como "colocar várias aranhas no meu campo". O pool Marvel inteiro tem **6 cartas
que criam token de Spider** (`card.py --search '(...) o:/create .*Spider creature
token/'`) e o deck já joga 4. A largura não vem de tokens — vem de **cópias de
Aranhas lendárias** sob `Spider-Verse`, que desliga o legend rule para Spiders.

→ Eixo "Token Generation" **morto**, absorvido por **Replicação**.
→ `Parallel Lives` fica multiplicando zero (4 enablers no deck): corte.

**3. Base de mana era o gargalo real.** 40 terras, mas **16 entrando viradas**,
num deck WUBRG com comandante MV 5. 8 delas eram Towns de Final Fantasy — fora
do tema e sempre viradas. Existem duais em `msc` que entram **desviradas** com
2+ oponentes (Bountiful Promenade, Luxury Suite, Spectator Seating, Rejuvenating
Springs). **Avengers Tower** é auto-include: toda lenda de Homem-Aranha tem o
tipo `Hero`.

**4. Anti-sinergias encontradas.**
- `Spider-Man Noir`: "whenever a creature you control **attacks alone**" — num
  deck go-wide você nunca ataca sozinho.
- `Villainous Wrath`: wipe simétrico de {3}{B}{B} que destrói o próprio board,
  sem upside para quem está à frente no tabuleiro.
- `Blasphemous Act` **fica**: com `Heroic Intervention` / `Spectacular Spider-Man`
  (sac: hexproof + indestructible no time) ele vira assimétrico, e é dano —
  indestructible salva.

### Nota de regras registrada

`Cosmic Spider-Man` buffa "other **Spiders** you control". As faces frontais de
`Peter Parker`, `Miles Morales` e `Gwen Stacy` são *Human … Hero* — **não são
Spiders até transformar**. `Guy in the Chair` (Human Advisor) também não é.

### Repetições aceitas (Princípio 7 cede ao flavor)

O pool é fechado por restrição temática. `Fellwar Stone`, `Blasphemous Act`,
`Sol Ring`, `Command Tower`, `Path of Ancestry`, `Arcane Signet` repetem com
outros decks sem substituto razoável dentro de Marvel. Ver `decks/repeticoes-ok.md`.

---

## Sessão 2026-08-26 — revisão 1 APLICADA (25 entram / 25 saem)

### Decisões do Felipe nesta rodada

| Ponto | Decisão |
|---|---|
| Terrenos e ramp | aprovados na íntegra |
| Sensational Spider-Man | **fica** — nenhuma alternativa Spider melhor no mesmo slot |
| Symbiote Spider-Man | **trocado por Mary Jane Watson** |
| Spider-UK | **trocado por School Daze** |
| Amazing Acrobatics | **fica** — "choose one or both" (Princípio 3); leva TD a 12, a referência exata |
| Final Showdown | **recusado** |
| Kindred Dominance, Three Steps Ahead, Spider-Byte | aprovados |
| Helm of the Host | **entra** |

Como as três entradas de compra ficaram (em vez de duas), cortou-se **um segundo
Mountain** para levar os terrenos a 38 — a referência da CZ. R era a cor mais
servida (11 fontes) e caiu para 10, equilibrada com as outras.

### O achado da rodada: Mary Jane Watson

`{1}{G/W}` · set **SPM** · *Whenever a Spider you control enters, draw a card.
This ability triggers only once each turn.*

Duas manas, flavor 100% Homem-Aranha, e é o payoff exato do eixo de Replicação:
cada cópia do Rite of Replication, Helm of the Host, Impostor Syndrome e The
Clone Saga vira uma carta. Não é Spider (Human Performer) e portanto não recebe
o buff do comandante — é motor puro, e não precisa ser mais que isso.

### Correção sobre o Sensational Spider-Man

Registrado para não se repetir a leitura otimista: o gatilho põe **um** stun
counter e depois permite remover até três *entre todas as permanentes*. Como o
counter é removido quando a criatura destravaria, na prática ele **compra 1 por
ataque**, não 3. Continua bom (Aranha de 3 manas com compra recorrente + trava
de blocker), mas não é um motor de 3 cartas.

### Calibração final

| Categoria | Antes | Depois | Ref. |
|---|---|---|---|
| Land | 40 | **38** | 38 ✅ |
| Ramp | 7 | **10** | 10 ✅ |
| Card Advantage | 2 | **9** | 12 |
| Targeted Disruption | 10 | **12** | 12 ✅ |
| Mass Disruption | 4 | 4 | 6 |
| Plan Card | 36 | **26** | 30 |

Fontes de cor: B9 / G9 / R10 / U10 / W9. Terras sempre-viradas: 16 → 11.
Curva com pico em 2 e mv5 caindo de 9 para 7.

Eixo **Copy** saiu de 3 para **6 cópias** — dentro da janela `late`, deixou de
ser Armadilha das 4 cópias.

### Desvios conscientes (não são lacunas)

- **Plan Card 26 vs 30.** É a compressão que o template exige (Princípio 2).
  Quatro das entradas de Card Advantage — Sensational Spider-Man, Mary Jane
  Watson, The Clone Saga, Spider-Byte — são Aranhas ou peças de cópia. A
  densidade temática real segue em ~30; mudou a coluna, não a carta.

### Lacunas abertas (próxima onda, nesta ordem)

1. **Proteção: 3 cópias** (Heroic Intervention, Lightning Greaves, Hide on the
   Ceiling) + Spectacular Spider-Man. Num go-wide de Bracket 3 isso é pouco —
   um wipe adversário é a derrota. É a lacuna nº 1 restante.
2. **Mass Disruption em 4** (Blasphemous Act, Kindred Dominance, Arachnogenesis,
   Comeuppance). Dois wipes reais, ambos utilizáveis de forma unilateral, mas
   a categoria pede 6.

---

# Sessão 3 — 2026-08-26 — a onda de proteção (APLICADA)

Retomada do tópico que Felipe adiou na sessão 2 ("antes de discutirmos proteção,
vamos revisar aqui"). Proteção estava em 3 cópias para uma janela `mid` que pede
8 — dentro da Armadilha das 4 cópias.

## Inventário: o pool tem só 4 proteções em massa

A varredura completa de spm/spe/pspm/mar/msh/msc está registrada em `musa.md` e
é definitiva. Heroic Intervention já estava no deck; entraram Clever Concealment
e Invisible Force Field; T'Challa's Protection (= Teferi's Protection, arte Jack
Kirby, set `mar`) foi **recusada por Felipe** para manter o deck em 0 game
changers.

## Entradas (4)

| Carta | mv | Papel |
|---|---|---|
| **Spider-Man, To the Rescue** `{2}{G/W}` | 3 | flash + Spider legend + indestrutível no ETB |
| **Clever Concealment** `{2}{W}{W}` | 4 | convoke; phase out escapa de destroy, exílio, sacrifício e -X/-X |
| **Invisible Force Field** `{1}{W}` | 2 | rebound = dois turnos protegidos por uma carta |
| **Spectacular Tactics** `{1}{W}` | 2 | modal hexproof-ou-remoção; carta do set `spm` |

Clever Concealment e Invisible Force Field são Marvel-não-Aranha (`msc`),
sinalizadas carta a carta conforme a regra da sessão 1. Não existe alternativa
Aranha — o pool não tem.

**Loop confirmado (achado do Felipe):** Spider-Man, To the Rescue **se vira
sozinho** no ETB ("you may tap him"), sem atacar. Isso o torna alvo natural do
web-slinging de Spider-Sense `{U}`, Scarlet Spider `{R}{G}`, Silk e Spider-Man
India — desconta a mágica devolvendo ele, e o flash o recoloca em campo para
outro indestrutível.

## Ajuste de rótulo, não de carta

- **Spectacular Spider-Man**: `Spider Legend` → `Protecao`. O sac dele dá
  hexproof + indestrutível ao time todo; é essa a razão do slot.
- **SP//dr, Piloted by Peni**: `Plan Card` → **`Card Advantage`** (correção de
  erro meu, apontado por Felipe). Com Spider-Man, Miles Morales pondo contador
  em *cada* outra criatura ao entrar e ao atacar, o board fica todo *modified* e
  o SP//dr saca uma carta por criatura que conecta.

## Spider-Punk: eu propus cortar, Felipe manteve — e estava certo

Minha objeção: as duas linhas estáticas são simétricas, e com ele em campo o
deck desliga 7 das próprias cartas — Counterspell, Amazing Acrobatics,
Spider-Sense, Three Steps Ahead e Mystic Confluence por "spells and abilities
can't be countered"; Arachnogenesis e Comeuppance por "damage can't be
prevented".

O que eu não pesei: **ele é peça de finalização, não corpo genérico.**

1. `Other Spiders you control have riot` — as cópias do **Rite of Replication
   kickado sob Spider-Verse entram com haste e atacam no mesmo turno**. Sem ele,
   5 cópias ficam paradas um turno inteiro esperando o wipe adversário.
2. `Damage can't be prevented` — impede que fog do oponente anule o alfa.

**Decisão: fica.** O custo é consciente e está registrado na `nota` da carta no
`deck.yaml` para não ser reproposto.

Gwenom, Remorseless e SP//dr também foram mantidos a pedido do Felipe (Gwenom
como Bolas's Citadel ambulante; SP//dr por ser Spider legend + card advantage).

## Tabela final aplicada — 4 por 4

| Tirar | mv | Motivo |
|---|---|---|
| Spinneret and Spiderling | 1 | corpo mais fraco do eixo Spider Legend |
| Ponder | 1 | velocity puro, net 0 cartas, zero impacto no board; única carta sem eixo |
| Team Transmitter | 3 | o mais fraco dos cinco ramps de 3 manas — o ganho de vida por Hero é irrelevante |
| Mystic Confluence | 5 | mv5 competindo com o deploy do comandante MV5; o counterspell mais caro de uma suíte que o Spider-Punk deixa dormente |

Web-Warriors foi cogitado por Felipe, mas **já havia sido cortado na revisão 1**
("ETB de uso único a MV5") — mesma leitura dele.

## Calibração depois

| Categoria | antes | depois | ref |
|---|---|---|---|
| Land | 38 | 38 ✅ | 38 |
| Ramp | 10 | 9 ✅ | 10 |
| Card Advantage | 9 | 10 ✅ | 12 |
| Targeted Disruption | 12 | 11 ✅ | 12 |
| Mass Disruption | 4 | 4 | 6 |
| Plan Card | 26 | 27 | 30 |

Eixo Proteção **3 → 8** (janela `mid` pede 8, fechado). Curva mv5 de 7 para 6.
Fontes de cor inalteradas: B9 G9 R10 U10 W9. **Game changers: 0.**

Pela primeira vez todas as seis categorias estão dentro da tolerância de ±2,
exceto Plan Card em 27.

## Lacuna que continua aberta

**Mass Disruption em 4** contra referência 6 (Blasphemous Act, Kindred Dominance,
Arachnogenesis, Comeuppance). É o único eixo ainda na Armadilha das 4 cópias.
Com 8 cópias de proteção no deck, um wipe simétrico a mais ficou barato de
apertar.
