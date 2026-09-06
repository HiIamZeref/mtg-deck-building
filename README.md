# mtg — repositório de decks de Commander

Skill `mtg-consultant` (v4) + os decks. A skill é a lógica e é portável; os
decks são os dados e são seus.

## Setup

```bash
pip install -r requirements.txt
git init && git add -A && git commit -m "estado inicial"
```

O histórico do git é feature, não burocracia: `git log decks/toph/` mostra a
evolução do deck com o motivo de cada corte.

## Estrutura

```
.claude/skills/mtg-consultant/   # a skill — lógica, portável
├── SKILL.md
├── references/                  # metodologia e números
├── templates/                   # musa.md, pool.yaml, deck.yaml, decisions.md
└── scripts/                     # card.py, validate_deck.py, scan.py, ...
decks/                           # seus dados
├── staples.md                   # GERADO
├── repeticoes-ok.md             # repetições aceitas
└── <slug>/
CONTEXT.md                       # glossário: categoria, eixo, papel, alvo...
docs/adr/                        # decisões caras de reverter
```

## Verificar a instalação

```bash
python3 .claude/skills/mtg-consultant/scripts/card.py --self-test
python3 .claude/skills/mtg-consultant/scripts/card.py "Sol Ring"
```

O `--self-test` valida o parsing sem rede. O segundo comando é o primeiro que
toca o Scryfall de verdade — se ele funcionar, tudo funciona.

## Dois fluxos

**Deck novo:** conversa sobre o comandante → `musa.md` com os eixos e seus papéis
→ teste de viabilidade dos eixos → declara a calibração → monta a lista bloco a
bloco → calibra → exporta.

**Deck existente:** cola a lista (export do Moxfield ou anotada com
`1 Carta - Eixo`) → importa → preenche os efeitos → reconstrói a musa → rotula →
migra o schema → calibra → diagnostica.

**Triagem (opcional, antes do deck novo):** cola as cartas que te interessam →
`moxfield.py --pool` → vira `pool.yaml`, lido como evidência sobre a musa, nunca
como conteúdo do deck.

## A construção é copiloto

A skill não monta o deck sozinha. Ela avança por **portões** — musa, eixos,
calibração, e um bloco de cartas por vez — e para em cada um esperando você. Nas
escolhas de carta ela traz mais candidatos do que vagas, com o tradeoff de cada
um, e quem escolhe é você. Para o comportamento antigo, peça **"modo autônomo"**.

Detalhes em `.claude/skills/mtg-consultant/references/persistence.md`.

## Migração é preguiçosa

Nenhum deck migra por projeto. Cada deck migra na primeira vez que você quiser
mexer nele. O custo de rotular as 99 é pago uma vez; da segunda revisão em
diante o ciclo é importar → calibrar → diagnosticar.

Deck sem `schema: 4` no `deck.yaml` continua válido: o validador roda igual e
**suprime** as cobranças novas (papel, calibração, finishers), em vez de encher o
relatório de ruído em deck que você não pediu para revisar.
