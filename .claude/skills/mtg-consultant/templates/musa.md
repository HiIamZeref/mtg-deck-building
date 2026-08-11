# Musa — <Nome do Comandante>

> Escrito no PASSO 1, antes de escolher a primeira carta. Este arquivo é o
> contrato do deck: todo passo seguinte é conferido contra ele. Se a musa
> mudar no meio da construção, **registre a mudança aqui em vez de sobrescrevê-la**.

**Identidade de cor:** <ex.: Gruul — RG>
**Bracket-alvo:** <1–5>
**Turno-alvo de vitória:** <ex.: T4–5>
**Modo usado:** <Template Completo (A) / Micro-Deck 33×3 (B)>

## Estado de mesa vitorioso

<Descreva o board exato que ganha o jogo, com o turno. Não "vencer com
criaturas grandes" — mas "T4–5, comandante + 1 criatura com ≥3 counters,
2 land drops no turno, trample, poder dobrado = 21+ em um jogador".>

## Problema estrutural do comandante

<Qual é a fraqueza natural desta carta? Como a estratégia a subverte?
Este é o passo que separa um deck com identidade de um "good stuff" colorido.>

## Orçamento de mana da win con

- Peças necessárias: <carta A (mv X) + carta B (mv Y) + ...>
- Total: <N> manas
- Teto do Bracket-alvo: <B2 = 45 / B3 = 35 / B4 = 15>
- Cabe? <sim / não — se não, a estratégia é estruturalmente falha>

## Eixos

> Máximo 5–6. Cada eixo carrega a query que o define — é ela que permite o
> teste de viabilidade (`scan.py --viabilidade`) e a varredura de set novo.
> `janela` é o horizonte da régua de cópias: early = 12, mid = 8, late = 5–6.

- id: <NOME DO EIXO> | janela: <early|mid|late> | query: <query Scryfall>
- id: <NOME DO EIXO> | janela: <early|mid|late> | query: <query Scryfall>

## Teste das 3 Perguntas, ancorado neste deck

1. Gera a condição de vitória? → <o que isso significa AQUI>
2. Cava/seleciona para achar a condição de vitória? → <idem>
3. Impede os oponentes de vencerem antes? → <idem>

## Histórico da musa

> Não apague eixos mortos. Registrar por que um eixo caiu impede que a mesma
> carta seja proposta de novo daqui a seis meses.

- <data> — versão inicial.
