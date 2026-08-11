# Protocolo de Busca: Scryfall, EDHREC e web_search

## A fronteira de verificação (regra operacional)

| Situação | O que fazer |
|---|---|
| Carta está no `deck.yaml` com `oracle` preenchido | **confie no arquivo** — foi buscada e datada |
| Carta não está no deck, ou está sem `oracle` | **`scripts/card.py` obrigatório** antes de qualquer afirmação |

Não há exceção para "essa eu conheço bem". O cache só é um atalho seguro
enquanto a fronteira for respeitada.

```bash
python3 scripts/card.py "Beast Within"
python3 scripts/card.py --fill decks/<slug>/deck.yaml
python3 scripts/card.py --search 'o:"amass" id<=ubr' --count
```

O `card.py` usa o endpoint de coleção do Scryfall, então 100 cartas saem em
duas requisições. Nunca vale a pena "economizar" uma busca.

---

> **Leia este arquivo sempre que precisar verificar uma carta, achar redundância por função, ou validar um Bracket/game changer.** Regra de ouro repetida: **nunca afirme texto ou efeito de uma carta sem verificar na fonte canônica.** MTG tem mais de 25.000 cartas, errata frequente e lançamentos constantes; os nomes nas fontes originais desta skill chegaram distorcidos por transcrição fonética. O próprio BDD (Henzie) valida tudo em Scryfall antes de afirmar.

---

## Scryfall — a ferramenta central

URL base: `https://scryfall.com/search?q=<query>`. Carta específica: `https://scryfall.com/card/<set>/<número>`.

### Validar texto completo de uma carta
Sempre que o usuário mencionar uma carta da qual você não tem certeza absoluta, ou de set recente (últimos 12 meses): busque pelo nome e leia o oracle text. Confirme se a carta tem **target**, se é efeito global, se tem condições (intervening-'if'), se é triggered ou replacement.

### Buscar redundância por **função** (não por nome) — a técnica central
A redundância funcional (a Armadilha das 4 cópias exige cartas diferentes que cumprem a mesma função) se encontra buscando a **keyword exata do efeito**, não nomes conhecidos. Extraia a frase-chave da carta principal e busque por ela com `o:"..."`.

Sintaxe útil:
- `o:"frase exata"` — texto do oracle contém a frase.
- combinar termos: `o:"whenever you cast" o:"copy"` (ambos presentes).
- filtrar tipo: `t:creature`, `t:instant`; cor/identidade: `id:wur`, `c:r`; custo: `cmc<=2`.
- `is:game-changer` — a carta está na lista oficial de game changers.

**Tabela de queries prontas** (validar os resultados; nomes podem ter mudado):

| Função procurada | Query Scryfall |
|---|---|
| Dobrar triggers de cast (estilo Harmonic Prodigy) | `o:"whenever you cast" o:"copy"` |
| Comprar ao causar dano de combate (estilo Curiosity) | `o:"deals combat damage to a player" o:"draw"` |
| Mana ao conjurar mágica (estilo Birgi) | `o:"whenever you cast" o:"add {r}"` |
| Dreno/dano por total de vida (estilo Aetherflux) | `o:"life total" o:"each"` |
| Ramp permanente barato | `(o:"search your library for a" o:"land") cmc<=3` |
| Card Advantage líquido barato | `o:"draw two cards" cmc<=2 t:instant` |
| Wipe real de criaturas | `o:"destroy all creatures"` ou `o:"each creature" o:"damage"` |
| Cantrip de seleção (Velocity) | `(o:"scry" or o:"look at the top") o:"draw a card" cmc<=1` |

### Verificar se uma carta é game changer
`is:game-changer name:"<nome da carta>"`. Use isto antes de afirmar que uma carta é (ou não é) game changer — a lista muda (ex.: Mana Crypt e Dockside foram removidos). Ver `references/brackets.md` para a lista por cor.

---

## EDHREC — popularidade e alta sinergia por comandante

URL base: `https://edhrec.com/commanders/<slug>` (nome em lowercase com hífens; ex.: `https://edhrec.com/commanders/vivi-ornitier`).

**Use para:**
- Cartas mais populares e **high-synergy** do comandante.
- Game changers presentes no arquétipo (aba própria).
- Comparar inclusões entre decks do mesmo arquétipo.
- Encontrar high-synergy cards com **baixa adoção** (Princípio 8 — Aventura).

> **Ressalva do BDD (importante).** EDHREC serve para **preencher lacunas com cartas confiáveis** e para **validar popularidade** — **não** para copiar a estratégia central, que deve ser **única**. O BDD critica listas de EDHREC como "Flavor-town" subótimas (caso Sauron) e nota que ele **não contém** peças-chave de decks excêntricos (caso Golbez/Apocalypse Demon, ausente do EDHREC). Use EDHREC para os "vegetais" e redundâncias vanilla, nunca para definir a Musa.

---

## web_search

Use para o que Scryfall e EDHREC não cobrem:
- Regras específicas de **interação** entre cartas (confirme em fonte canônica de regras).
- **Banlist** atual do Commander.
- Decks de **referência** por Bracket.

---

## Regra de ouro (repetida)
Nunca afirme texto, efeito, custo, tipo ou legalidade de uma carta de memória. Verifique. Quando não conseguir verificar, diga que é um ponto a confirmar em vez de afirmar.
