# Musa — Sauron, the Dark Lord

> Contrato do deck. Todo passo é conferido contra este arquivo. Se a musa mudar,
> a mudança é **registrada no histórico**, nunca sobrescrita.

**Identidade de cor:** Grixis — UBR
**Bracket-alvo:** 3 (Upgraded)
**Turno-alvo de vitória:** T7
**Modo usado:** Template Completo (A)

## Estado de mesa vitorioso

T7: Sauron em campo, **um** Army com 10+ counters escolhido como Ring-bearer,
com menace ou inbloqueável ativo. O Army ataca, conecta, e cada oponente perde 3
pela quarta habilidade do Anel; o dano de combate tenta o Anel de novo, o Sauron
descarta a mão e compra 4. No turno seguinte o Army é convertido em dano direto —
Gravitic Punch ou Fling na cabeça de quem estiver mais perto de vencer.

Não é um plano de ir largo. É **um corpo só, grande, que precisa conectar.**

## Problema estrutural do comandante

Sauron custa 6 em três cores e o payoff dele é condicional a **um Army conectar
em combate** — mas o Army nasce 0/0 e o oponente sabe exatamente o que matar.
Todo o valor do deck fica concentrado num único permanente, que é o pior lugar
para concentrar valor num formato com wraths.

A estratégia subverte isso em três frentes:

1. **Evasão como prioridade, não como bônus.** Menace (Warg Rider, Great
   Ugly-Looking Goblin), trample (Great Goblin, Foul-Hearted; Orcish Siegemaster)
   e inbloqueável repetível (Corsairs of Umbar). A primeira habilidade do Anel
   ainda torna o Ring-bearer imune a bloqueio por criaturas de poder maior — e o
   Army cresce até quase nada ter poder maior.
2. **Os wipes viram combustível.** Fall of Cair Andros amassa X para cada
   excess noncombat damage em criatura adversária. Blasphemous Act, Chandra's
   Ignition e Widespread Brutality deixam de ser risco e viram reset que
   devolve um Army maior do que o que morreu.
3. **Seguro contra o ponto único de falha.** The Ozolith recolhe os counters
   quando o Army morre; Orcish Medicine e Without Weakness dão indestructible;
   Lazotep Plating dá hexproof a você e a tudo que controla.

## Orçamento de mana da win con

- Peças: Sauron, the Dark Lord (6) + um Amass Engine, ex. Saruman, the White
  Hand (4) + habilitador de conexão, ex. Corsairs of Umbar (4) + conversor,
  ex. Gravitic Punch (4)
- **Total: 18 manas**
- Teto do Bracket 3: **35**
- Cabe? **Sim, com folga.** A win con não é o gargalo — o gargalo é ter as três
  cores no turno em que o comandante desce.

## Eixos

- id: **AMASS ENGINE** | janela: mid | query: `id<=ubr f:commander o:"amass" (o:"whenever" or o:"at the beginning")`
- id: **ARMY BUFFER** | janela: mid | query: `id<=ubr f:commander (o:"Armies you control" or (o:"Orcs" and o:"Goblins" and o:"you control"))`
- id: **RING ENGINE** | janela: mid | query: `id<=ubr f:commander o:"the Ring tempts you"`
- id: **PROTECAO DO ARMY** | janela: late | query: `id<=ubr f:commander (o:"hexproof" or o:"indestructible") cmc<=3`
- id: **FINISHER** | janela: late | query: `id<=ubr f:commander (o:"sacrifice a creature" o:"damage equal to") or o:"double strike"`

## Teste das 3 Perguntas, ancorado neste deck

1. **Gera a condição de vitória?** → amassa, dá evasão/counters ao Army, protege
   o Army, ou converte o poder do Army em dano.
2. **Cava para achar a condição?** → compra líquida, ou tenta o Anel (as duas
   coisas se cruzam: o Anel É o motor de compra).
3. **Impede os oponentes de vencerem antes?** → remoção pontual, counterspell,
   ou wipe. Wipe neste deck responde às duas: também alimenta Fall of Cair Andros.

## Fatos de regra que o deck depende (verificados no oracle)

- **Amass põe counters em UM Army.** Não gera exércitos no plural; se você não
  controla nenhum, cria um token 0/0 e depois põe os counters. O Army acumula
  tipos (Orc + Goblin + Zombie) conforme os amass diferentes.
- **Mauhúr é replacement effect**, não trigger: soma +1 counter por *evento* de
  amass (amass 3 vira 4, não 6) e não é dobrado por dobradores de trigger.
- **O emblema do Anel torna seu Ring-bearer legendário.** É por isso que One Ring
  to Rule Them All (destroy all nonlegendary creatures) é wipe unilateral aqui.
- **São necessárias 4 tentações** para destravar a quarta habilidade do Anel
  (cada oponente perde 3 por dano de combate). Contar tentações é pilotagem.

## Histórico da musa

- **Amass Payoff — MORTO.** O pool real em Grixis não sustentava eixo próprio.
  Absorvido como sub-rótulo dentro de FINISHER (The Great Goblin). **Não
  repropor como eixo.**
- **2026-08-11 — RING ENGINE promovido a eixo.** Estava presente em 7 cartas da
  lista sem nunca ter sido declarado. O comandante tem as duas pontas do motor
  (Army conecta → Anel tenta → descarta a mão e compra 4), então o Anel não é
  tema: é o que converte dano em cartas.
- **2026-08-11 — versão reconstruída.** A musa anterior (5 eixos, queries nunca
  rodadas) foi perdida antes de qualquer commit. Esta versão foi escrita a
  partir da musa declarada pelo Felipe + leitura do oracle das 100.
