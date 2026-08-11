#!/usr/bin/env python3
"""
validate_deck.py — relatorio de calibracao de um deck.

FILOSOFIA (nao negociavel): este script NAO reprova decks. Os numeros
38/10/12/12/6/30 sao valores de REFERENCIA. Tolerancia de +/-2 por categoria e
principio explicito da metodologia — um deck 95% alinhado funciona muito bem.
O que o script faz e mostrar ONDE o deck se afasta da referencia, para que o
desvio seja uma decisao consciente (gatilho legitimo) em vez de um acidente.

Uso:
    python3 validate_deck.py decks/toph/deck.yaml
    python3 validate_deck.py decks/toph/deck.yaml --json
"""
import argparse
import json
import sys
from collections import Counter, defaultdict

import yaml

TEMPLATE = {
    "Land": 38, "Ramp": 10, "Card Advantage": 12,
    "Targeted Disruption": 12, "Mass Disruption": 6, "Plan Card": 30,
}
ORDEM = ["Land", "Ramp", "Card Advantage", "Targeted Disruption",
         "Mass Disruption", "Plan Card"]
TOLERANCIA = 2
ALIASES = {
    "land": "Land", "terreno": "Land", "lands": "Land", "terrenos": "Land",
    "ramp": "Ramp",
    "card advantage": "Card Advantage", "ca": "Card Advantage",
    "targeted disruption": "Targeted Disruption", "td": "Targeted Disruption",
    "mass disruption": "Mass Disruption", "md": "Mass Disruption",
    "plan card": "Plan Card", "plan": "Plan Card", "pc": "Plan Card",
    "plan cards": "Plan Card",
    "commander": "Commander", "comandante": "Commander",
}
CURVA_REF = {1: 9, 2: 18, 3: 15, 4: 10, 5: 5, 6: 5}
REGUA = {"early": 12, "mid": 8, "late": 6}
REGUA_LABEL = {"early": "turnos 1-3", "mid": "ate o turno ~6", "late": "ate o turno ~10"}


def norm(cat):
    if not cat:
        return None
    return ALIASES.get(str(cat).strip().lower(), str(cat).strip())


def analisar(deck):
    cards = deck.get("cards") or []
    achados = {"erros": [], "avisos": [], "info": []}

    sem_categoria = [c["nome"] for c in cards if not norm(c.get("categoria"))]
    sem_oracle = [c["nome"] for c in cards if not c.get("oracle")]

    cats = Counter(norm(c.get("categoria")) for c in cards
                   if norm(c.get("categoria")))
    total = len(cards)

    # --- tamanho do deck
    esperado = 100
    if total != esperado:
        achados["erros"].append(
            f"Deck tem {total} cartas (Commander exige {esperado} com o comandante)."
        )

    # --- categorias vs referencia
    linhas = []
    for cat in ORDEM:
        atual, ref = cats.get(cat, 0), TEMPLATE[cat]
        delta = atual - ref
        if abs(delta) <= TOLERANCIA:
            status = "na referencia"
        elif abs(delta) <= TOLERANCIA * 2:
            status = "desvio"
        else:
            status = "DESVIO SIGNIFICATIVO"
        linhas.append({"categoria": cat, "atual": atual, "referencia": ref,
                       "delta": delta, "status": status})
        if status == "DESVIO SIGNIFICATIVO":
            achados["avisos"].append(
                f"{cat}: {atual} vs referencia {ref} ({delta:+d}). "
                "Gatilho legitimo ou lacuna? Ver proportions.md secoes 3 e 8."
            )

    # --- salvaguarda dos wipes reais (dentro dos 6 de Mass Disruption)
    wipes = [c["nome"] for c in cards
             if norm(c.get("categoria")) == "Mass Disruption" and c.get("wipe")]
    if cats.get("Mass Disruption", 0) and len(wipes) < 2:
        achados["avisos"].append(
            f"Apenas {len(wipes)} wipe(s) real(is) marcado(s) em Mass Disruption. "
            "A metodologia exige >=2-3 varreduras de tabuleiro genuinas — "
            "6 cartas de goad/fog nao sao botao de panico. Marque 'wipe: true' "
            "nas que forem varredura real."
        )

    # --- regua de copias por eixo
    eixos_meta = {e["id"] if isinstance(e, dict) and "id" in e else e.get("nome"): e
                  for e in (deck.get("eixos") or []) if isinstance(e, dict)}
    por_eixo = defaultdict(list)
    for c in cards:
        if c.get("eixo"):
            por_eixo[str(c["eixo"]).strip()].append(c["nome"])

    regua = []
    for eixo, nomes in sorted(por_eixo.items()):
        meta = eixos_meta.get(eixo, {})
        janela = (meta.get("janela") or "").strip().lower() or None
        exigido = REGUA.get(janela)
        item = {"eixo": eixo, "copias": len(nomes), "janela": janela,
                "exigido": exigido}
        if exigido:
            item["ok"] = len(nomes) >= exigido
            if not item["ok"]:
                achados["avisos"].append(
                    f"Eixo '{eixo}': {len(nomes)} copias para janela "
                    f"'{janela}' ({REGUA_LABEL[janela]}), que pede {exigido}."
                )
        if len(nomes) <= 4:
            achados["avisos"].append(
                f"Eixo '{eixo}' com {len(nomes)} copias — Armadilha das 4 copias: "
                "estatisticamente equivale a nao jogar o efeito."
            )
        regua.append(item)

    # --- curva de mana (exclui terrenos)
    curva = Counter()
    for c in cards:
        if norm(c.get("categoria")) == "Land" or c.get("terreno"):
            continue
        mv = c.get("mv")
        if mv is None:
            continue
        curva[min(int(mv), 6) if mv >= 1 else 0] += 1

    # --- fontes de cor
    identidade = [x.upper() for x in (deck.get("color_identity") or [])]
    fontes = Counter()
    for c in cards:
        if not (norm(c.get("categoria")) == "Land" or c.get("terreno")):
            continue
        for cor in c.get("cores") or []:
            fontes[cor.upper()] += 1

    gcs = [c["nome"] for c in cards if c.get("game_changer")]

    if sem_categoria:
        achados["erros"].append(
            f"{len(sem_categoria)} carta(s) sem categoria — a calibracao fica "
            "incompleta ate rotular todas."
        )
    if sem_oracle:
        achados["info"].append(
            f"{len(sem_oracle)} carta(s) sem oracle text. Rode: card.py --fill"
        )

    return {
        "deck": deck.get("deck"), "commander": deck.get("commander"),
        "total": total, "bracket_alvo": deck.get("bracket_alvo"),
        "turno_alvo": deck.get("turno_alvo"),
        "categorias": linhas, "wipes": wipes, "regua": regua,
        "curva": dict(sorted(curva.items())), "fontes_cor": dict(fontes),
        "identidade": identidade, "game_changers": gcs,
        "sem_categoria": sem_categoria, "sem_oracle": sem_oracle,
        "achados": achados,
    }


def imprimir(r):
    print(f"\n{'='*66}")
    print(f"  {r['commander'] or r['deck']}  —  relatorio de calibracao")
    print(f"  {r['total']} cartas | Bracket-alvo {r['bracket_alvo']} | "
          f"turno-alvo {r['turno_alvo']}")
    print(f"{'='*66}\n")

    print("CATEGORIAS (valores de referencia, nao criterio de reprovacao)")
    print(f"  {'categoria':<22}{'deck':>6}{'ref':>6}{'delta':>8}   situacao")
    for l in r["categorias"]:
        print(f"  {l['categoria']:<22}{l['atual']:>6}{l['referencia']:>6}"
              f"{l['delta']:>+8}   {l['status']}")

    if r["regua"]:
        print("\nREGUA DE COPIAS POR EIXO")
        for e in r["regua"]:
            alvo = f"  (janela {e['janela']}: pede {e['exigido']})" if e["exigido"] else ""
            print(f"  {e['eixo']:<32}{e['copias']:>3} copias{alvo}")

    if r["curva"]:
        print("\nCURVA DE MANA (magicas; referencia CZ entre parenteses)")
        for mv, qtd in r["curva"].items():
            ref = CURVA_REF.get(mv)
            label = f"{mv}+" if mv >= 6 else str(mv)
            barra = "#" * qtd
            print(f"  mv {label:<3}{qtd:>3} {barra}" + (f"   (ref {ref})" if ref else ""))

    if r["fontes_cor"]:
        print("\nFONTES DE COR EM TERRENOS")
        for cor, n in sorted(r["fontes_cor"].items()):
            print(f"  {cor}: {n}")

    if r["game_changers"]:
        print(f"\nGAME CHANGERS ({len(r['game_changers'])}) — ver brackets.md")
        for g in r["game_changers"]:
            print(f"  - {g}")

    a = r["achados"]
    for titulo, chave in (("PENDENCIAS", "erros"), ("PONTOS DE ATENCAO", "avisos"),
                          ("NOTAS", "info")):
        if a[chave]:
            print(f"\n{titulo}")
            for msg in a[chave]:
                print(f"  * {msg}")

    print("\nNenhum numero acima reprova o deck. Desvios sao material para a "
          "conversa:\n  gatilho legitimo (proportions.md) ou lacuna a corrigir?\n")


def main():
    p = argparse.ArgumentParser(description="Relatorio de calibracao de deck.")
    p.add_argument("deck_yaml")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    with open(args.deck_yaml) as f:
        deck = yaml.safe_load(f) or {}
    r = analisar(deck)

    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        imprimir(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
