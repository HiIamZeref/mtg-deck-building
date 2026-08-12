# Decisões — Y'shtola, Night's Blessed

## 2026-08-12 — Sessão 1: import, calibração e diagnóstico da musa

**Contexto.** O Felipe pediu para reorientar o deck em torno da musa "cópias da
Y'shtola", motivado pelo set Marvel Super Heroes (MSH/MSC, 26/06/2026).

### O que foi feito

- Deck importado (100 cartas exatas) e oracle text preenchido via Scryfall.
- Categorias derivadas do oracle. Calibração rodada.

### Achados

1. **O eixo-musa tem 0 cartas reais.** Papalymo Totolymo e Queza, Augur of
   Agonies estavam rotulados "Yshtola Copy", mas nenhum dos dois copia nada —
   são pingers/drenos independentes. O eixo existia só na intenção.

2. **Clown Car: 14 eixos rotulados** contra o máximo de 5–6 do Princípio 6.
   **Todos os 14 caem na Armadilha das 4 cópias** (≤4 cartas cada). O deck não
   tem um plano; tem catorze meios-planos.

3. **A trava do gatilho.** Y'shtola só pinga com noncreature MV ≥ 3. Contagem
   real: **28 mágicas ligam** (30 contando Exsanguinate e Torment of Hailfire
   com X ≥ 1), **18 não ligam** — e as que não ligam são justamente o pacote
   barato de ramp e interação (Sol Ring, 3 Talismans, Arcane Signet, Fellwar
   Stone, Thought Vessel, Swords to Plowshares, Curiosity, Mystic Remora).

4. **A trava da lenda.** Copiar a carta pura mata uma das duas pela legend rule.
   Descobertos os três contornos e, principalmente, os dois **quebradores da
   regra**: Council of Reeds (MSH) e Sakashima of a Thousand Faces.

5. **Mass Disruption em 3/6** e **Plan Card em 25/30** (desvio significativo).

6. **1 game changer** (Bolas's Citadel). A lista já é legalmente **Bracket 3**
   (o teto é 3 GCs). Sobram 2 slots de GC, que o Felipe optou por **não** usar
   com tutores/cartas "absurdas".

### Decisões tomadas

- **"Pinger" NÃO é cortado.** O Felipe cotou o eixo à corte. Diagnóstico
  contrário e registrado: Papalymo e os tokens de Wizard replicam a habilidade
  da Y'shtola **sem** a trava de MV ≥ 3, o que os torna a redundância funcional
  barata do eixo de cópia — exatamente o que a Armadilha das 4 cópias exige.
  Absorvido em **MULTIPLICACAO DE PINGUE**.
- **"Stax" + "Spell Punish" fundidos** em **PRISAO E TAXA** (4 e 3 cópias
  isoladas → acima do limiar quando juntos).
- **Cost Reducer mantido e promovido.** Redução de custo não altera mana value,
  então reducers aumentam o número de gatilhos por turno em vez de anulá-los.

- **"Kefka's Tower" resolvido:** é o print de Final Fantasy de **Bolas's
  Citadel** (informado pelo Felipe). Corrigido no `deck.yaml` com `nota`.
- **Bracket 3 confirmado pelo Felipe**, com a ressalva explícita: *sem tutores
  rápidos nem game changers "absurdos"*. Registrado como restrição do deck.
- **Orçamento:** sem teto rígido; recomendar o melhor e decrementar sob demanda.

## 2026-08-12 — Pesquisa EDHREC (pedida pelo Felipe)

Fonte: `edhrec.com/commanders/yshtola-nights-blessed`. Temas adotados pela
comunidade: **Control (2.9K) · Spellslinger (1.8K) · Lifegain (1.1K) ·
Burn (827)**.

### Achados que mudam o plano

1. **Delney, Streetwise Lookout** (+31% sinergia) — *"If a triggered ability of a
   creature you control with power 2 or less triggers, that ability triggers an
   additional time."* **Y'shtola é 2/4 — power 2.** Delney **dobra o pingue
   dela**. E dobra Papalymo (1/2), Kambal (2/3), Council of Reeds (2/2) e os
   tokens de Wizard (0/1). É "mais uma cópia de cada pinger" em uma carta de 3.
2. **Rite of Replication** (+14%) — kicker {5} cria **cinco** cópias. Com Council
   of Reeds ou Sakashima em campo, são cinco Y'shtolas. MV 4 (kicker não muda
   mana value), então ela mesma liga o gatilho.
3. **Multiversal Recruitment é a carta nova nº 1** do comandante no EDHREC — a
   comunidade chegou ao mesmo eixo de cópia por conta própria.
4. **O ganho de vida da Y'shtola é texto morto hoje.** O deck ganha vida e não
   faz nada com ela. Pool de conversão vida→dreno em WUB: **12 cartas**
   (Vito, Sanguine Bond, Exquisite Blood, Cliffhaven Vampire, Marauding
   Blight-Priest, Vizkopa Guildmage, Starscape Cleric, Oloro, Defiant Bloodlord,
   Epicure of Blood, + Enduring Tenacity e South Wind Avatar já na lista).
5. **Enduring Tenacity e South Wind Avatar estavam cotadas a corte pelo Felipe** —
   são justamente as duas peças desse motor que ele já tem.

### Outras cartas de alta sinergia verificadas

Emet-Selch of the Third Seat (+45%, recasta instant/sorcery do cemitério quando
oponentes perdem vida), Lyse Hext (+44%, noncreature spells custam {1} menos),
G'raha Tia, Scion Reborn (+30%), Hermes, Overseer of Elpis (+21%), Circle of
Power (+33%, mais um token de Wizard pinger), Relic of Legends (+43%, já na
lista), Aetherflux Reservoir (wincon alternativo de lifegain).

### Cartas avaliadas e ainda não decididas (pool do eixo de cópia)

Quebradores da legend rule: Council of Reeds {2}{U}, Sakashima of a Thousand
Faces {3}{U}. Cópias não-lendárias: Multiversal Recruitment {3}{U} (+flashback),
Quantum Misalignment {4}{U} (+rebound), Spark Double {3}{U}, Irenicus's Vile
Duplication {3}{U}, Helm of the Host {4} (motor repetível), Loki, Lord of
Misrule {3}{U} (cópia em massa — finisher), Multiversal Incursion {5}{U}{U}.
Cópias por renome: Chameleon, Master of Disguise {3}{U} (+mayhem), Impossible
Man {2}{U}, Taskmaster, Mercenary Mimic {2}{U}{B}. Pingers extras: The Destined
Black Mage {2}{B}, Circle of Power {3}{B}. Cópia de habilidade: Echo, Perceptive
Prodigy {2}{U}.
