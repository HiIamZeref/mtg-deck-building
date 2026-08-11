# Persistência: formato dos arquivos e uso dos scripts

> Leia este arquivo antes de criar ou editar qualquer coisa em `decks/`.
> **O registro é contínuo, não um passo final** — o arquivo cresce junto com a
> decisão, não depois dela.

## Princípio de manutenção

**Mantido à mão apenas o que script nenhum consegue derivar:** `musa.md` e
`decisions.md`. Todo o resto é regenerável. É o que evita o repo apodrecer
depois de dois meses sem uso.

## Estrutura

```
decks/
├── staples.md            # GERADO por staples.py — não editar
├── repeticoes-ok.md      # repetições já aceitas (mantido à mão)
└── <slug>/
    ├── musa.md           # o contrato do deck
    ├── deck.yaml         # fonte da verdade
    ├── decisions.md      # log de por quê
    └── moxfield.txt      # GERADO por moxfield.py --export
```

## Eixo ≠ categoria

As duas classificações coexistem e ambas são necessárias:

| | Pergunta que responde | Exemplo |
|---|---|---|
| **eixo** | que coisa do meu plano essa carta faz | `Earthbend Engine` |
| **categoria** | que função estrutural ocupa no 38/10/12/12/6/30 | `Plan Card` |

Arcane Signet tem categoria (`Ramp`) e não tem eixo — é infraestrutura.
**Divisão de trabalho: o usuário dá o eixo, o agente deriva a categoria** a
partir do oracle text e mostra para ele confirmar. A derivação segue as regras
de cômputo de `proportions.md` seções 3 e 7 — em particular:

- ritual de mana de uso único **não** conta em Ramp
- proteção própria **não** conta em Targeted Disruption (é Plan Card)
- MDFC conta **1-para-1 como terreno**
- cada carta entra em **uma** categoria só; double-duty é bônus, não cota

## Campos do `deck.yaml`

**Técnicos — preenchidos por `card.py --fill`, NUNCA editados à mão:**
`mv`, `custo`, `cores`, `tipo`, `oracle`, `layout`, `terreno`, `mdfc`,
`game_changer`, `fetched`, `scryfall_uri`.

**De julgamento — humanos:**
`categoria`, `eixo`, `nota`, `wipe`.

`wipe: true` marca varredura de tabuleiro **real** dentro de Mass Disruption. O
validador cobra ≥2. Goad, fog e taxação não são wipe.

## O bloco `descartadas`

Registrar a rejeição vale mais que registrar a aceitação — a aceitação já está
visível na lista. Toda carta avaliada e recusada entra aqui com motivo e data.
É o que impede o agente de repropor a mesma carta em três semanas.

## O bloco `eixos`

Espelha os eixos do `musa.md`. Cada um carrega `janela`, que alimenta a régua de
cópias no validador:

| janela | horizonte | cópias exigidas |
|---|---|---|
| `early` | turnos 1–3 | 12 |
| `mid` | até o turno ~6 | 8 |
| `late` | até o turno ~10 | 5–6 |

## Scripts

Todos rodam a partir da **raiz do repo**.

```bash
# buscar carta / preencher deck / contar pool de uma query
python3 .claude/skills/mtg-consultant/scripts/card.py "Beast Within"
python3 .claude/skills/mtg-consultant/scripts/card.py --fill decks/toph/deck.yaml
python3 .claude/skills/mtg-consultant/scripts/card.py --search 'o:"landfall" id<=rg' --count

# importar do Moxfield (aceita export cru OU lista anotada com " - Eixo")
python3 .claude/skills/mtg-consultant/scripts/moxfield.py --import lista.txt \
    --deck decks/toph/deck.yaml --commander "Toph, the First Metalbender" \
    --slug toph --bracket 3 --turno 6

# exportar de volta
python3 .claude/skills/mtg-consultant/scripts/moxfield.py --export decks/toph/deck.yaml \
    > decks/toph/moxfield.txt

# relatório de calibração (NÃO reprova nada)
python3 .claude/skills/mtg-consultant/scripts/validate_deck.py decks/toph/deck.yaml

# teste de viabilidade dos eixos (passo 2.5) e varredura de set novo
python3 .claude/skills/mtg-consultant/scripts/scan.py decks/toph/musa.md --viabilidade
python3 .claude/skills/mtg-consultant/scripts/scan.py --todos --set THE

# índice invertido de repetições (Princípio 7)
python3 .claude/skills/mtg-consultant/scripts/staples.py -o decks/staples.md
```

## O que o `validate_deck.py` NÃO faz

Ele **não reprova decks**. Os números são referência; a tolerância de ±2 por
categoria é princípio explícito da metodologia. O relatório existe para que o
desvio seja uma **decisão consciente** (gatilho legítimo de `proportions.md`)
em vez de um acidente. Ao ler a saída, a pergunta certa nunca é "passou?", e sim
**"esse desvio é gatilho legítimo ou é lacuna?"**.

## Ordem de leitura numa sessão

1. `decks/<slug>/musa.md` — o contrato
2. `decks/<slug>/deck.yaml` — a lista com os efeitos já verificados
3. `decks/<slug>/decisions.md` — só se a pergunta for "por que isso está assim?"
4. `decks/staples.md` — antes de sugerir qualquer carta nova
