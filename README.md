# mtg — repositório de decks de Commander

Skill `mtg-consultant` (v3) + os decks. A skill é a lógica e é portável; os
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
├── templates/                   # musa.md, deck.yaml, decisions.md
└── scripts/                     # card.py, validate_deck.py, scan.py, ...
decks/                           # seus dados
├── staples.md                   # GERADO
├── repeticoes-ok.md             # repetições aceitas
└── <slug>/
```

## Verificar a instalação

```bash
python3 .claude/skills/mtg-consultant/scripts/card.py --self-test
python3 .claude/skills/mtg-consultant/scripts/card.py "Sol Ring"
```

O `--self-test` valida o parsing sem rede. O segundo comando é o primeiro que
toca o Scryfall de verdade — se ele funcionar, tudo funciona.

## Dois fluxos

**Deck novo:** conversa sobre o comandante → `musa.md` com os eixos → teste de
viabilidade dos eixos → monta a lista → calibra → exporta.

**Deck existente:** cola a lista (export do Moxfield ou anotada com
`1 Carta - Eixo`) → importa → preenche os efeitos → reconstrói a musa → rotula →
calibra → diagnostica.

Detalhes em `.claude/skills/mtg-consultant/references/persistence.md`.

## Migração é preguiçosa

Nenhum deck migra por projeto. Cada deck migra na primeira vez que você quiser
mexer nele. O custo de rotular as 99 é pago uma vez; da segunda revisão em
diante o ciclo é importar → calibrar → diagnosticar.
