---
status: accepted
---

# Uma carta conta em mais de uma categoria

O template da The Command Zone #658 soma **108** cartas para um deck de 100, e soma
108 exatamente porque cartas cumprem mais de um papel estrutural — o próprio episódio
usa Agadeem's Awakening (terreno + mágica), landcycling (terreno + ramp) e Vandalblast
(remoção pontual + varredura) como exemplos. A v3 desta skill fez o oposto: proibiu
contagem dupla e alocou cada carta a uma categoria só. A v4 volta a contar como a
fonte conta — `categoria` passa a ser uma lista, com a função principal no índice 0.

## Considered Options

A regra da v3 não era ingênua, e é por isso que este registro existe. Ela protegia
contra **mascaramento**: com contagem múltipla, qualquer lacuna se fecha no papel
(Ramp em 7 vira 10 marcando três MDFCs como ramp), e o relatório de calibração perde
o valor de diagnóstico. Havia também uma razão matemática: os números da metodologia
são hipergeométricos, e "12 Targeted Disruption ≈ 70,4% de resposta até o T2"
pressupõe 12 cartas que você lançaria como remoção — um terreno que vira remoção por
5 manas no late soma 1 na coluna sem sustentar a probabilidade.

Manter a v3 custava fidelidade à fonte e tornava a categoria Plan Card mentirosa: nos
decks deste repo, entre 2 e 31 cartas por deck serviam o plano e desapareciam da
contagem porque tinham sido alocadas a outra categoria.

## Consequences

A trava perdida é substituída por três mecanismos, e não por confiança:

- **Contagem principal vs. efetiva.** A principal conta só o índice 0. Ela existe para
  responder "e se eu contar só o papel primário?", que é o diagnóstico que expõe deck
  inflado. Categoria que só alcança a referência graças a papéis secundários é
  sinalizada explicitamente — é o caso que quebra a hipergeométrica.
- **Orçamento de double-duty = 8.** O excedente do template (108 − 100) é o número de
  cartas dobradas que ele já pressupõe. Saldo muito acima de 8 indica metas batidas no
  relatório e não na mesa.
- **Critério de admissão.** O segundo uso precisa ser acessível numa partida típica,
  sem condição rara nem custo proibitivo.

Consequências operacionais: o `deck.yaml` ganha `schema: 4`; decks em schema 3
continuam válidos (o validador aceita string e lista) e migram preguiçosamente, na
primeira vez que forem revisados. A regra antiga de que MDFC conta "1-para-1 como
terreno" cai junto.
