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
    ├── pool.yaml         # triagem: cartas de interesse, antes de existir deck
    ├── deck.yaml         # fonte da verdade
    ├── decisions.md      # log de por quê
    └── moxfield.txt      # GERADO por moxfield.py --export
```

## As três classificações

Coexistem, são independentes e **nenhuma implica a outra**. Glossário canônico em
`CONTEXT.md`, na raiz do repo.

| | Pergunta que responde | Onde vive | Exemplo |
|---|---|---|---|
| **categoria** | que função estrutural ocupa no 38/10/12/12/6/30 | carta (lista) | `[Ramp, Card Advantage]` |
| **eixo** | qual parte do plano essa carta faz | carta (lista) | `[LANDFALL]` |
| **papel** | de que modo esse eixo serve o plano | **eixo**, não carta | `enabler` |

Arcane Signet tem categoria (`Ramp`), não tem eixo nem papel — é infraestrutura.
**Ter eixo não concede categoria:** uma carta de ramp com landfall é `[Ramp]` +
`eixo: [LANDFALL]`, e **não** é Plan Card (que é a categoria residual).

**Divisão de trabalho: o usuário dá o eixo, o agente deriva a categoria** a
partir do oracle text e mostra para ele confirmar. A derivação segue as regras
de cômputo de `proportions.md` seções 3 e 7 — em particular:

- ritual de mana de uso único **não** conta em Ramp
- proteção própria **não** conta em Targeted Disruption (é Plan Card)
- a carta conta em **todas** as categorias que realmente cumpre, com a principal
  no índice 0; o segundo uso precisa ser acessível numa partida típica
- MDFC conta nas duas faces que forem reais (não é mais 1-para-1 como terreno)

**Única exceção do papel:** o comandante declara o seu no próprio card entry. Ele
não é membro do plano, é a premissa dele — ver `proportions.md` seção 3.

## Campos do `deck.yaml`

**Técnicos — preenchidos por `card.py --fill`, NUNCA editados à mão:**
`mv`, `custo`, `cores`, `tipo`, `oracle`, `layout`, `terreno`, `mdfc`,
`game_changer`, `fetched`, `scryfall_uri`.

**De julgamento — humanos:**
`categoria` (lista), `eixo` (lista), `papel` (só no comandante), `nota`, `wipe`,
`finisher`, e os blocos `eixos` e `calibracao`.

`wipe: true` marca varredura de tabuleiro **real** dentro de Mass Disruption. O
validador cobra ≥2. Goad, fog e taxação não são wipe.

`finisher: true` marca carta que **fecha o jogo**, não que só gera valor. O
validador cobra ≥3, e elas devem ser as mesmas nomeadas no "estado de mesa
vitorioso" do `musa.md` (`proportions.md` seção 6).

## O bloco `calibracao`

O alvo que **este** deck declara, com o gatilho que o justifica. Cobre categorias e
eixos:

```yaml
calibracao:
  Mass Disruption:
    alvo: 3
    gatilho: empirico
    detalhe: jogado ~15 partidas; wipe extra matava mais o meu board que a mesa
  eixos:
    BLINDAGEM:
      alvo: 6
      gatilho: comandante-no-eixo
      detalhe: o proprio comandante concede a protecao, entao 8 copias e redundante
```

O relatório passa a mostrar **principal · efetiva · alvo · referência CZ**. Desvio com
gatilho declarado vira linha informativa; desvio **sem** gatilho é o que aparece em
pontos de atenção. A referência da CZ nunca some da tela — sem ela, o `alvo` viraria
um jeito de o deck se aprovar sozinho.

Gatilhos válidos e suas procedências: `proportions.md` seção 9. Nome fora do catálogo
gera aviso. O catálogo cresce: padrão que se repete em 2–3 decks é promovido de
`empirico` a gatilho nomeado.

## `schema` e migração preguiçosa

`schema: 4` no `deck.yaml` declara que o deck usa categoria/eixo em lista, `papel`,
`calibracao` e `finisher`.

**Deck sem o marcador continua válido e não é cobrado.** O validador aceita
`categoria`/`eixo` em string, roda tudo o que sabe rodar, **suprime as cobranças
novas** e imprime uma linha só dizendo que o deck está em schema 3. Nenhum deck migra
por projeto — cada um migra na primeira vez que você quiser mexer nele, como passo do
WORKFLOW B.

Migrar não é só acrescentar campos: é **reler os rótulos** sob a regra de contagem
nova, porque eles foram atribuídos sob a regra "uma categoria só".

## O `pool.yaml` — a triagem

A lista que você monta no Scryfall/EDHREC **antes** de existir deck: cartas que te
interessam para aquele comandante. Campos: `nome`, `palpite` (o eixo que você imagina)
e `nota`; os técnicos vêm de `card.py --fill`, igual ao deck.

Ele entra em dois momentos, e a separação é o que evita Building Backwards:

1. **Na Fase 0, como evidência sobre a musa — nunca como conteúdo do deck.** A pergunta
   é "o que essas cartas revelam sobre o deck que você quer jogar?". Musa e eixos são
   aprovados **antes** de qualquer carta do pool ser colocada.
2. **No portão 4, como primeira fonte de candidatos.** Cada carta termina no `deck.yaml`,
   fica no pool, ou vai para `descartadas` com motivo. Nada evapora.

> 🚨 **Carta do pool passa pelo Teste das 3 Perguntas igual a qualquer outra.** Ter sido
> escolhida por você antes não a isenta. `palpite` é hipótese a testar, não rótulo. Se um
> eixo só existe para acomodar cartas do pool, isso é o alarme — não o objetivo.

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

# triagem: lista anotada com " - Palpite" vira pool.yaml
python3 .claude/skills/mtg-consultant/scripts/moxfield.py --pool triagem.txt \
    --out decks/toph/pool.yaml
python3 .claude/skills/mtg-consultant/scripts/card.py --fill decks/toph/pool.yaml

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

# em quais decks uma carta candidata já está (pega até as que estão em um só)
python3 .claude/skills/mtg-consultant/scripts/staples.py --onde "Carta A" "Carta B"
```

## O que o `validate_deck.py` NÃO faz

Ele **não reprova decks**. Os números são referência; a tolerância de ±2 por
categoria é princípio explícito da metodologia. O relatório existe para que o
desvio seja uma **decisão consciente** (gatilho legítimo de `proportions.md`)
em vez de um acidente. Ao ler a saída, a pergunta certa nunca é "passou?", e sim
**"esse desvio é gatilho legítimo ou é lacuna?"**.

## Ordem de leitura numa sessão

1. `CONTEXT.md` (raiz) — o glossário, se houver dúvida de vocabulário
2. `decks/<slug>/musa.md` — o contrato
3. `decks/<slug>/deck.yaml` — a lista com os efeitos já verificados, o
   `calibracao` (desvios já decididos) e o `schema`
4. `decks/<slug>/pool.yaml` — se existir, antes de sugerir carta nova
5. `decks/<slug>/decisions.md` — só se a pergunta for "por que isso está assim?"
6. `staples.py --onde` — ao sugerir carta nova, para **avisar** em quais decks ela
   já está (nunca para deixar de sugerir)
