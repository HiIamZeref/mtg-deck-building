#!/usr/bin/env python3
"""
validate_deck.py — relatorio de calibracao de um deck.

FILOSOFIA (nao negociavel): este script NAO reprova decks. Os numeros
38/10/12/12/6/30 sao valores de REFERENCIA. Tolerancia de +/-2 por categoria e
principio explicito da metodologia — um deck 95% alinhado funciona muito bem.
O que o script faz e mostrar ONDE o deck se afasta da referencia, para que o
desvio seja uma decisao consciente (gatilho legitimo) em vez de um acidente.

Desvio COM gatilho declarado no bloco 'calibracao' vira linha informativa.
Desvio SEM gatilho e a unica coisa que aparece em pontos de atencao.

SCHEMA: decks em schema 3 (categoria/eixo em string, sem papel/calibracao/
finisher) continuam validos. As cobrancas novas ficam suprimidas ate o deck
declarar 'schema: 4'. Ver references/persistence.md.

Uso:
    python3 validate_deck.py decks/toph/deck.yaml
    python3 validate_deck.py decks/toph/deck.yaml --json
"""
import argparse
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations

import yaml

TEMPLATE = {
    "Land": 38, "Ramp": 10, "Card Advantage": 12,
    "Targeted Disruption": 12, "Mass Disruption": 6, "Plan Card": 30,
}
ORDEM = ["Land", "Ramp", "Card Advantage", "Targeted Disruption",
         "Mass Disruption", "Plan Card"]
TOLERANCIA = 2
# 108 (soma do template) - 100 (deck) = cartas dobradas que o template pressupoe
ORCAMENTO_DOUBLE_DUTY = 8
MIN_WIPES = 2
MIN_FINISHERS = 3
SCHEMA_ATUAL = 4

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
PAPEIS = ["enabler", "payoff", "enhancer"]

# proportions.md secao 9 — nome fora daqui gera aviso
CATALOGO_GATILHOS = {
    "comandante-caro", "curva-baixa", "smootheners-densos", "mdfc-na-base",
    "comandante-no-eixo", "comandante-enhancer", "baixo-poder-individual",
    "meta-agressivo", "empirico",
}


def como_lista(valor):
    """Aceita string (schema 3) ou lista (schema 4). Preserva a ordem."""
    if valor is None:
        return []
    if isinstance(valor, (list, tuple)):
        itens = list(valor)
    else:
        itens = [valor]
    return [str(x).strip() for x in itens if x is not None and str(x).strip()]


def norm_cat(cat):
    return ALIASES.get(str(cat).strip().lower(), str(cat).strip())


def cats_de(card):
    """Categorias normalizadas da carta. Indice 0 = principal."""
    return [norm_cat(c) for c in como_lista(card.get("categoria"))]


def eixos_de(card):
    return como_lista(card.get("eixo"))


def analisar(deck):
    cards = deck.get("cards") or []
    achados = {"erros": [], "avisos": [], "info": []}
    schema = deck.get("schema") or 3
    schema4 = schema >= SCHEMA_ATUAL

    calib = deck.get("calibracao") or {}
    calib_cat = {norm_cat(k): v for k, v in calib.items()
                 if k != "eixos" and isinstance(v, dict)}
    calib_eixo = {str(k).strip(): v
                  for k, v in (calib.get("eixos") or {}).items()
                  if isinstance(v, dict)}

    sem_categoria = [c["nome"] for c in cards if not cats_de(c)]
    sem_oracle = [c["nome"] for c in cards if not c.get("oracle")]

    principal = Counter()
    efetiva = Counter()
    extras = 0
    for c in cards:
        cs = cats_de(c)
        if not cs:
            continue
        principal[cs[0]] += 1
        for cat in dict.fromkeys(cs):  # dedup preservando ordem
            efetiva[cat] += 1
        extras += len(dict.fromkeys(cs)) - 1

    total = len(cards)

    # --- tamanho do deck
    if total != 100:
        achados["erros"].append(
            f"Deck tem {total} cartas (Commander exige 100 com o comandante)."
        )

    # --- categorias: principal | efetiva | alvo | referencia
    linhas = []
    for cat in ORDEM:
        prin, efet, ref = principal.get(cat, 0), efetiva.get(cat, 0), TEMPLATE[cat]
        decl = calib_cat.get(cat) or {}
        alvo = decl.get("alvo")
        gatilho = (decl.get("gatilho") or "").strip() or None
        base = alvo if alvo is not None else ref
        delta = efet - base

        if abs(delta) <= TOLERANCIA:
            status = "na referencia" if alvo is None else "no alvo declarado"
        elif abs(delta) <= TOLERANCIA * 2:
            status = "desvio"
        else:
            status = "DESVIO SIGNIFICATIVO"

        linhas.append({"categoria": cat, "principal": prin, "efetiva": efet,
                       "alvo": alvo, "gatilho": gatilho, "referencia": ref,
                       "delta": delta, "status": status})

        # desvio declarado sai do ruido; sem gatilho, e o que merece atencao
        if alvo is not None and gatilho and alvo != ref:
            achados["info"].append(
                f"{cat}: {efet} contra referencia {ref} — desvio declarado "
                f"(alvo {alvo}, gatilho '{gatilho}')."
            )
        elif status == "DESVIO SIGNIFICATIVO":
            achados["avisos"].append(
                f"{cat}: {efet} vs referencia {ref} ({delta:+d}), sem gatilho "
                "declarado. Gatilho legitimo ou lacuna? Ver proportions.md "
                "secoes 3, 8 e 9 — e declare em 'calibracao' se for decisao."
            )

        # categoria que so alcanca a referencia gracas as secundarias
        if schema4 and efet >= base - TOLERANCIA and prin < base - TOLERANCIA:
            achados["avisos"].append(
                f"{cat}: alcanca {efet} so gracas a papeis secundarios "
                f"(contagem principal: {prin}). Os numeros da metodologia sao "
                "hipergeometricos — confira se essas cartas realmente cumprem "
                "essa funcao numa partida tipica."
            )

    # --- saldo de double-duty (orcamento embutido no template: 108 - 100)
    if schema4 and extras > ORCAMENTO_DOUBLE_DUTY:
        achados["avisos"].append(
            f"Saldo de double-duty: {extras} papeis secundarios declarados, "
            f"contra o orcamento de {ORCAMENTO_DOUBLE_DUTY} que o template "
            "pressupoe (108-100). Quantos desses voce realmente usa numa "
            "partida tipica?"
        )

    # --- salvaguarda dos wipes reais (dentro dos 6 de Mass Disruption)
    wipes = [c["nome"] for c in cards
             if "Mass Disruption" in cats_de(c) and c.get("wipe")]
    if efetiva.get("Mass Disruption", 0) and len(wipes) < MIN_WIPES:
        achados["avisos"].append(
            f"Apenas {len(wipes)} wipe(s) real(is) marcado(s) em Mass Disruption. "
            "A metodologia exige >=2-3 varreduras de tabuleiro genuinas — "
            "6 cartas de goad/fog nao sao botao de panico. Marque 'wipe: true' "
            "nas que forem varredura real."
        )

    # --- salvaguarda dos finishers (espelha a dos wipes)
    finishers = [c["nome"] for c in cards if c.get("finisher")]
    if schema4 and len(finishers) < MIN_FINISHERS:
        achados["avisos"].append(
            f"Apenas {len(finishers)} carta(s) marcada(s) 'finisher: true' "
            f"(piso {MIN_FINISHERS}). 'payoff' e largo e pode esconder a "
            "ausencia de um fecho real. Se voce nao consegue nomear suas "
            "finishers, o deck nao tem teto — e elas devem ser as mesmas do "
            "'estado de mesa vitorioso' do musa.md."
        )

    # --- eixos: metadados declarados
    eixos_meta = {}
    for e in (deck.get("eixos") or []):
        if not isinstance(e, dict):
            continue
        eid = str(e.get("id") or e.get("nome") or "").strip()
        if eid:
            eixos_meta[eid] = e

    por_eixo = defaultdict(list)
    for c in cards:
        for eixo in dict.fromkeys(eixos_de(c)):
            por_eixo[eixo].append(c["nome"])

    comandante = next((c for c in cards if "Commander" in cats_de(c)), None)
    eixos_do_comandante = set(eixos_de(comandante)) if comandante else set()

    regua = []
    for eixo, nomes in sorted(por_eixo.items()):
        meta = eixos_meta.get(eixo, {})
        janela = (meta.get("janela") or "").strip().lower() or None
        decl = calib_eixo.get(eixo) or {}
        alvo = decl.get("alvo")
        gatilho = (decl.get("gatilho") or "").strip() or None
        exigido = alvo if alvo is not None else REGUA.get(janela)

        item = {"eixo": eixo, "copias": len(nomes), "janela": janela,
                "papel": (meta.get("papel") or "").strip().lower() or None,
                "alvo": alvo, "gatilho": gatilho,
                "exigido": exigido, "regua": REGUA.get(janela),
                "tem_comandante": eixo in eixos_do_comandante}

        if exigido:
            item["ok"] = len(nomes) >= exigido
            if not item["ok"]:
                if gatilho:
                    achados["info"].append(
                        f"Eixo '{eixo}': {len(nomes)} copias — desvio declarado "
                        f"(alvo {alvo}, gatilho '{gatilho}')."
                    )
                else:
                    msg = (f"Eixo '{eixo}': {len(nomes)} copias para janela "
                           f"'{janela}' ({REGUA_LABEL.get(janela, janela)}), "
                           f"que pede {exigido}.")
                    if item["tem_comandante"]:
                        msg += (" O comandante ocupa este eixo — o efeito ja esta "
                                "garantido na zona de comando. Se o desvio for "
                                "intencional, declare com o gatilho "
                                "'comandante-no-eixo'.")
                    achados["avisos"].append(msg)

        if len(nomes) <= 4 and not gatilho:
            achados["avisos"].append(
                f"Eixo '{eixo}' com {len(nomes)} copias — Armadilha das 4 copias: "
                "estatisticamente equivale a nao jogar o efeito."
            )
        regua.append(item)

    # --- matriz de sobreposicao entre eixos
    sobreposicao = []
    conjuntos = {e: set(n) for e, n in por_eixo.items()}
    for a, b in combinations(sorted(conjuntos), 2):
        comum = conjuntos[a] & conjuntos[b]
        if comum:
            menor = min(len(conjuntos[a]), len(conjuntos[b])) or 1
            sobreposicao.append({"eixos": [a, b], "compartilhadas": len(comum),
                                 "fracao_do_menor": round(len(comum) / menor, 2),
                                 "cartas": sorted(comum)})
    sobreposicao.sort(key=lambda s: -s["compartilhadas"])
    for s in sobreposicao:
        if s["fracao_do_menor"] >= 0.5:
            achados["avisos"].append(
                f"Eixos '{s['eixos'][0]}' e '{s['eixos'][1]}' compartilham "
                f"{s['compartilhadas']} cartas ({int(s['fracao_do_menor']*100)}% "
                "do menor). Dois eixos que dividem as mesmas cartas nao sao dois "
                "motores — sao um motor contado duas vezes. Sao o mesmo eixo com "
                "dois nomes?"
            )

    # --- papeis (agregado por eixo e por carta)
    papel_eixos = defaultdict(list)
    papel_cartas = Counter()
    for eixo, nomes in por_eixo.items():
        papel = (eixos_meta.get(eixo, {}).get("papel") or "").strip().lower()
        if papel:
            papel_eixos[papel].append({"eixo": eixo, "copias": len(nomes)})
            papel_cartas[papel] += len(nomes)

    papel_comandante = None
    if comandante:
        papel_comandante = (comandante.get("papel") or "").strip().lower() or None

    if schema4:
        for eixo in sorted(por_eixo):
            if not (eixos_meta.get(eixo, {}).get("papel") or "").strip():
                achados["info"].append(
                    f"Eixo '{eixo}' sem 'papel' declarado (enabler/payoff/enhancer)."
                )
        if not papel_comandante:
            achados["info"].append(
                "Comandante sem 'papel' declarado — ele e a lente de leitura do "
                "deck inteiro (proportions.md secao 3)."
            )
        # o unico teste cobrado entre papeis
        if papel_cartas.get("enhancer", 0) > papel_cartas.get("enabler", 0):
            achados["avisos"].append(
                f"MULTIPLICAR ZERO: {papel_cartas.get('enhancer', 0)} cartas "
                f"'enhancer' contra {papel_cartas.get('enabler', 0)} 'enabler'. "
                "Dobrar nada continua sendo nada — enhancer sem enabler ativo e "
                "carta morta."
            )
        if papel_comandante == "enhancer" and papel_cartas.get("enhancer", 0):
            achados["info"].append(
                "Comandante enhancer: a multiplicacao ja esta garantida na zona de "
                "comando. Redundancia de enhancer costuma ser a armadilha, nao a "
                "solucao — considere o gatilho 'comandante-enhancer'."
            )

    # --- gatilhos fora do catalogo
    if schema4:
        declarados = [(k, (v.get("gatilho") or "").strip())
                      for k, v in list(calib_cat.items()) + list(calib_eixo.items())]
        for alvo_nome, gat in declarados:
            if gat and gat not in CATALOGO_GATILHOS:
                achados["avisos"].append(
                    f"Gatilho '{gat}' (em {alvo_nome}) nao esta no catalogo da "
                    "proportions.md secao 9. Use um gatilho nomeado, ou "
                    "'empirico' com 'detalhe' contando o que aconteceu na mesa."
                )
            if gat == "empirico" and not (
                calib_cat.get(alvo_nome, calib_eixo.get(alvo_nome, {})) or {}
            ).get("detalhe"):
                achados["avisos"].append(
                    f"Gatilho 'empirico' em {alvo_nome} sem 'detalhe'. Ele e o "
                    "curinga justamente porque exige contar o que voce observou."
                )

    # --- curva de mana (exclui terrenos)
    curva = Counter()
    for c in cards:
        if "Land" in cats_de(c) or c.get("terreno"):
            continue
        mv = c.get("mv")
        if mv is None:
            continue
        curva[min(int(mv), 6) if mv >= 1 else 0] += 1

    # sugestao de gatilho: curva baixa explica menos terreno / menos ramp
    baratas = sum(q for mv, q in curva.items() if mv <= 3)
    magicas = sum(curva.values()) or 1
    if efetiva.get("Land", 0) < TEMPLATE["Land"] - TOLERANCIA and \
            not (calib_cat.get("Land") or {}).get("gatilho") and \
            baratas / magicas >= 0.7:
        achados["info"].append(
            f"Sugestao de gatilho: {baratas} de {magicas} magicas em mv<=3 "
            f"({int(100*baratas/magicas)}%). Se os terrenos abaixo de 38 forem "
            "intencionais, o gatilho e 'curva-baixa'."
        )

    # --- fontes de cor
    identidade = [x.upper() for x in (deck.get("color_identity") or [])]
    fontes = Counter()
    for c in cards:
        if not ("Land" in cats_de(c) or c.get("terreno")):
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
    if not schema4:
        achados["info"].append(
            f"Deck em schema {schema}: 'papel', 'calibracao' e 'finisher' ainda "
            "nao declarados, e as cobrancas novas ficam suprimidas. Migre quando "
            "for revisar (WORKFLOW B) — migrar e reler os rotulos sob a regra de "
            "contagem nova, nao so acrescentar campos."
        )

    return {
        "deck": deck.get("deck"), "commander": deck.get("commander"),
        "schema": schema, "schema4": schema4,
        "total": total, "bracket_alvo": deck.get("bracket_alvo"),
        "turno_alvo": deck.get("turno_alvo"),
        "categorias": linhas, "double_duty": extras,
        "orcamento_double_duty": ORCAMENTO_DOUBLE_DUTY,
        "wipes": wipes, "finishers": finishers,
        "regua": regua, "sobreposicao": sobreposicao,
        "papel_comandante": papel_comandante,
        "papel_eixos": {k: v for k, v in papel_eixos.items()},
        "papel_cartas": dict(papel_cartas),
        "curva": dict(sorted(curva.items())), "fontes_cor": dict(fontes),
        "identidade": identidade, "game_changers": gcs,
        "sem_categoria": sem_categoria, "sem_oracle": sem_oracle,
        "achados": achados,
    }


def imprimir(r):
    print(f"\n{'='*72}")
    print(f"  {r['commander'] or r['deck']}  —  relatorio de calibracao")
    print(f"  {r['total']} cartas | Bracket-alvo {r['bracket_alvo']} | "
          f"turno-alvo {r['turno_alvo']} | schema {r['schema']}")
    print(f"{'='*72}\n")

    print("CATEGORIAS (valores de referencia, nao criterio de reprovacao)")
    print(f"  {'categoria':<22}{'princ':>6}{'efet':>6}{'alvo':>6}{'ref':>6}"
          f"{'delta':>7}   situacao")
    for l in r["categorias"]:
        alvo = l["alvo"] if l["alvo"] is not None else "-"
        print(f"  {l['categoria']:<22}{l['principal']:>6}{l['efetiva']:>6}"
              f"{str(alvo):>6}{l['referencia']:>6}{l['delta']:>+7}   {l['status']}")
    if r["schema4"]:
        print(f"\n  saldo de double-duty: {r['double_duty']} "
              f"(orcamento do template: {r['orcamento_double_duty']})")

    if r["schema4"] and (r["papel_cartas"] or r["papel_comandante"]):
        print("\nPAPEIS (enabler / payoff / enhancer)")
        print(f"  comandante: {r['papel_comandante'] or 'nao declarado'}")
        for papel in PAPEIS:
            eixos = r["papel_eixos"].get(papel) or []
            if not eixos:
                continue
            detalhe = ", ".join(f"{e['eixo']} ({e['copias']})" for e in eixos)
            print(f"  {papel:<10}{r['papel_cartas'].get(papel, 0):>3} cartas "
                  f"em {len(eixos)} eixo(s): {detalhe}")

    if r["regua"]:
        print("\nREGUA DE COPIAS POR EIXO")
        for e in r["regua"]:
            partes = []
            if e["exigido"]:
                origem = "alvo" if e["alvo"] is not None else f"janela {e['janela']}"
                partes.append(f"{origem}: pede {e['exigido']}")
            if e["papel"]:
                partes.append(e["papel"])
            if e["tem_comandante"]:
                partes.append("contem o comandante")
            sufixo = f"  ({'; '.join(partes)})" if partes else ""
            print(f"  {e['eixo']:<32}{e['copias']:>3} copias{sufixo}")

    if r["sobreposicao"]:
        print("\nSOBREPOSICAO ENTRE EIXOS")
        for s in r["sobreposicao"]:
            print(f"  {s['eixos'][0]} ∩ {s['eixos'][1]}: {s['compartilhadas']} "
                  f"cartas ({int(s['fracao_do_menor']*100)}% do menor)")

    if r["schema4"] and r["finishers"]:
        print(f"\nFINISHERS ({len(r['finishers'])})")
        for f in r["finishers"]:
            print(f"  - {f}")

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
          "conversa:\n  gatilho legitimo (proportions.md secao 9) ou lacuna a "
          "corrigir?\n")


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
