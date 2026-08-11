# Sistema de Brackets do Commander

Use este arquivo sempre que precisar identificar ou validar o Bracket de um deck. **Os nomes e restrições seguem o sistema oficial Commander Brackets Beta da Wizards of the Coast.** A seção final acrescenta o eixo de **orçamento total de mana** do BDD, que cobre B2–B4.

## Tabela Geral

| Bracket | Nome oficial | Descrição | Restrições |
|---|---|---|---|
| **1** | **Exhibition** | Deck ultra-casual de Commander | ❌ Sem mass land denial · ❌ Sem extra turns · ❌ Sem combos infinitos de 2 peças · ❌ Sem game changers · ✅ Poucos tutores |
| **2** | **Core** | Equivalente a um precon atual médio | ❌ Sem mass land denial · ❌ Sem chaining extra turns · ❌ Sem combos infinitos de 2 peças · ❌ Sem game changers · ✅ Poucos tutores |
| **3** | **Upgraded** | Acima da força de um precon médio | ❌ Sem mass land denial · ❌ Sem chaining extra turns · ✅ Combos infinitos de 2 peças permitidos APENAS no late game · ✅ Até 3 game changers |
| **4** | **Optimized** | Commander de alto poder — "hora de soltar a vontade" | ✅ Sem restrições além da banlist oficial |
| **5** | **cEDH** | Alto poder com mentalidade competitiva e foco em metagame | ✅ Sem restrições além da banlist oficial |

## Diferenças críticas entre Brackets

**Bracket 1 (Exhibition) vs. Bracket 2 (Core):**
- A diferença principal é que **Exhibition proíbe extra turns completamente**, enquanto **Core proíbe apenas o chaining (encadeamento) de extra turns** — uma carta solta como Time Warp num Core é OK, mas não pode ser usada para encadear vários extra turns em sequência.
- Ambos proíbem combos de 2 peças e game changers.

**Bracket 2 (Core) vs. Bracket 3 (Upgraded):**
- **Core:** zero game changers, zero combos infinitos de 2 peças.
- **Upgraded:** até **3 game changers** e **combos infinitos de 2 peças permitidos no late game**.
- "Late game" significa que o combo não deve ser viável em turnos iniciais.

**Bracket 3 (Upgraded) vs. Bracket 4 (Optimized):**
- **Upgraded** ainda tem restrições: sem mass land denial, sem chaining extra turns, máximo 3 game changers, combos só no late game.
- **Optimized** não tem nenhuma dessas restrições — apenas a banlist oficial.

**Bracket 4 (Optimized) vs. Bracket 5 (cEDH):**
- Mecanicamente as regras são iguais (apenas banlist).
- A diferença é a **mentalidade**: Optimized é "high power casual" para mesas que querem jogos rápidos e potentes; cEDH é construído para vencer torneios competitivos com decisões focadas em metagame.

## Brackets como sistema sociomecânico (BDD)

O BDD trata Brackets não só pela velocidade de término, mas pelo **contrato social e tolerância emocional** dos participantes — e isso reverbera por todo o deck ("Knock-on Effects": terrenos, ramp, interação e proteção mudam junto):

- **Bracket 2 (Casual / "Beers & Board Games"):** ambiente relaxado; jogadores querem impacto visível no tabuleiro; cartas opressivas/travas são vetadas **socialmente**. Jogos vão tipicamente até os turnos **9–10**.
- **Bracket 3 (Semi-Competitive / Upgraded Precons):** ecossistema padrão da maioria engajada; interação pesada; encerramentos explosivos a partir do 5º turno aceitos. Jogos terminam por volta do **turno 7**.
- **Bracket 4 (Competitive / "No Holds Barred"):** "matar ou ser morto"; eficiência implacável e combos rápidos; letalidade precoce é estruturalmente necessária. Jogos terminam entre os **turnos 4 e 5**.

## Lista oficial de Game Changers

Atualizada até fev/2026 — use `is:game-changer` no Scryfall para a versão mais recente.

**Branco:** Drannith Magistrate, Enlightened Tutor, Farewell, Humility, Serra's Sanctum, Smothering Tithe, Teferi's Protection

**Azul:** Consecrated Sphinx, Cyclonic Rift, Expropriate, Fierce Guardianship, Force of Will, Gifts Ungiven, Intuition, Jin-Gitaxias Core Augur, Mystical Tutor, Narset Parter of Veils, Rhystic Study, Sway of the Stars, Thassa's Oracle, Urza Lord High Artificer

**Preto:** Ad Nauseam, Bolas's Citadel, Braids Cabal Minion, Demonic Tutor, Imperial Seal, Necropotence, Opposition Agent, Orcish Bowmasters, Tergrid God of Fright, Vampiric Tutor

**Vermelho:** Deflecting Swat, Gamble, Jeska's Will, Underworld Breach

**Verde:** Biorhythm, Crop Rotation, Food Chain, Gaea's Cradle, Natural Order, Seedborn Muse, Survival of the Fittest, Vorinclex Voice of Hunger, Worldly Tutor

**Multicolorido:** Aura Shards, Coalition Victory, Grand Arbiter Augustin IV, Kinnan Bonder Prodigy, Notion Thief, Winota Joiner of Forces, Yuriko the Tiger's Shadow

**Incolor/Artefato/Terreno:** Ancient Tomb, Chrome Mox, Field of the Dead, Glacial Chasm, Grim Monolith, Lion's Eye Diamond, Mana Vault, Mishra's Workshop, Mox Diamond, Panoptic Mirror, The One Ring, The Tabernacle at Pendrell Vale

> ⚠️ **Cartas que NÃO são Game Changers** (erro comum): Mystic Remora, Niv-Mizzet Parun, Thousand-Year Storm, Mana Crypt (removido da lista), Dockside Extortionist (removido). Sempre verifique via Scryfall com `is:game-changer` antes de afirmar.

**Para um commander específico:** busque no EDHREC em `https://edhrec.com/commanders/<slug>` e filtre pela aba "Game Changers".

---

## Orçamento Total de Mana por Bracket e a Regra da Condição de Vitória (BDD)

Este eixo vem do BDD e cobre **B2–B4**. A CZ não usa Brackets nem orçamento de mana no #658 — seu template cobre essencialmente a faixa B2–B3, e em B4+ os decks divergem demais para um template fixo. Não é contradição: é limite consciente de escopo.

### Recursos Finitos
O BDD trata o capital do jogador (cartas + mana) como um montante **englobado e esgotável** ao longo de toda a partida — "um balde com fundo fixo" — abandonando a métrica ilusória de mana-por-turno. Cada Bracket tem um teto de mana total gastável antes da tela de vitória/derrota:

| Bracket | Orçamento total de mana | Turno típico de término | Raciocínio |
|---|---|---|---|
| **Bracket 2** | **45 manas** | turnos 9–10 | ramp inicial + land drops consistentes somam até 45 no fim |
| **Bracket 3** | **35 manas** | ~turno 7 | maior densidade de interação afunila o jogo, limitando o acúmulo a 35 |
| **Bracket 4** | **15 manas** | turnos 4–5 | eficiência/combos forçam término precoce; limite absoluto ~15 |

### A Regra da Condição de Vitória (fórmula)
Some o custo de mana de **todas** as cartas que precisam ser conjuradas para estabelecer o estado de mesa vencedor. Esse somatório deve ser **≤ orçamento total de mana do Bracket-alvo**. Se a combinação de vitória custar mais do que o jogo permite acumular naquele Bracket, a estratégia é **estruturalmente falha** — o jogador perde antes de executá-la.

**Exemplos do BDD:**
- *Zhulodok em B4:* motor terminal de 3 mágicas custando **~7 manas** — cabe folgado no teto de 15.
- *Sauron em B2:* o combo de estopim custa ~10–13 manas isolado (pareceria letalidade de B4), mas exige ~7 ciclos após o Dark Lord chegar — empurrando o término ao T8–10, só viável no colchão de 45 manas do B2.

### Tríade de resoluções em caso de déficit
Se o custo da vitória exceder o orçamento, há exatamente três vias corretivas:
1. **Adicionar massa de ramp** para inflar o orçamento total daquela partida.
2. **Reduzir a curva / trocar a condição de vitória** por versões mais compactas que caibam no orçamento.
3. **Descer de Bracket** (realocar para um Bracket mais lento, cujo teto de turnos/recursos acomode a ineficiência).
