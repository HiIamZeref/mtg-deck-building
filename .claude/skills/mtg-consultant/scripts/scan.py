#!/usr/bin/env python3
"""
scan.py — roda as queries dos eixos contra o Scryfall.

Dois usos, mesmo motor:

  1. TESTE DE VIABILIDADE (passo 2.5 do workflow). Antes de escolher a primeira
     carta, conta quantas cartas existem de fato para cada eixo dentro da
     identidade de cor. Um eixo e uma afirmacao testavel: "existem cartas
     suficientes que fazem X". Testar isso custa uma query; descobrir tarde
     custa a lista inteira montada.

  2. VARREDURA DE SET NOVO. Mesmas queries, filtradas por set, para achar
     candidatos ja pre-categorizados por eixo quando sai colecao nova.

Uso:
    python3 scan.py decks/toph/musa.md --viabilidade
    python3 scan.py decks/toph/musa.md --set THB
    python3 scan.py --todos --set THB          # todos os decks em decks/
"""
import argparse
import re
import sys
from pathlib import Path

import card as card_mod

# Bloco de eixos no musa.md:
#   - id: EL | papel: enabler | janela: early | query: o:"..."
# Os campos do meio (papel, janela) sao opcionais e vem em qualquer ordem; so
# 'id' e 'query' sao obrigatorios. 'query' e sempre o ultimo, porque a propria
# query pode conter '|' (or do Scryfall).
EIXO_LINHA = re.compile(r"^\s*[-*]\s*id:\s*.+\|\s*query:\s*.+$", re.MULTILINE)
REGUA = {"early": 12, "mid": 8, "late": 6}
IDENTIDADE = re.compile(r"^\s*\*{0,2}identidade\s*(?:de\s*cor)?\*{0,2}\s*:\s*(.+)$",
                        re.IGNORECASE | re.MULTILINE)


def parse_eixo(linha):
    """'- id: X | papel: p | janela: j | query: q' -> dict. Query fica inteira."""
    corpo = linha.strip().lstrip("-*").strip()
    cabeca, _, query = corpo.partition("query:")
    eixo = {"id": None, "janela": None, "papel": None,
            "query": query.strip().strip("`")}
    for campo in cabeca.split("|"):
        chave, sep, valor = campo.partition(":")
        if not sep:
            continue
        chave, valor = chave.strip().lower(), valor.strip()
        if chave in ("id", "janela", "papel") and valor:
            valor = valor.strip("*").strip()   # ids as vezes vem em **negrito**
            eixo[chave] = valor.lower() if chave in ("janela", "papel") else valor
    return eixo


def ler_eixos(musa_path):
    texto = Path(musa_path).read_text()
    eixos = [e for e in (parse_eixo(m.group(0)) for m in EIXO_LINHA.finditer(texto))
             if e["id"] and e["query"]]
    return eixos, ler_identidade(texto)


GUILDAS = {
    "azorius": "WU", "dimir": "UB", "rakdos": "BR", "gruul": "RG",
    "selesnya": "GW", "orzhov": "WB", "izzet": "UR", "golgari": "BG",
    "boros": "RW", "simic": "GU", "esper": "WUB", "grixis": "UBR",
    "jund": "BRG", "naya": "RGW", "bant": "GWU", "abzan": "WBG",
    "jeskai": "URW", "sultai": "BGU", "mardu": "RWB", "temur": "GUR",
    "wubrg": "WUBRG", "cinco cores": "WUBRG", "five color": "WUBRG",
}


def ler_identidade(texto):
    """Aceita 'Gruul — RG', 'RG', 'U/B', 'mono-verde G'."""
    m = IDENTIDADE.search(texto)
    if not m:
        return ""
    linha = m.group(1).strip()
    for nome, cores in GUILDAS.items():
        if nome in linha.lower():
            return cores
    # aceita apenas tokens compostos INTEIRAMENTE por letras de cor,
    # para nao pescar letras de dentro de palavras ("mono-verde" -> "R")
    tokens = re.split(r"[^A-Za-z]+", linha.upper())
    cores = "".join(t for t in tokens if t and set(t) <= set("WUBRGC"))
    return "".join(dict.fromkeys(cores))


def montar_query(base, identidade, set_code=None):
    partes = [base]
    if identidade:
        partes.append(f"id<={identidade.lower()}")
    partes.append("legal:commander")
    if set_code:
        partes.append(f"set:{set_code.lower()}")
    return " ".join(partes)


def viabilidade(eixos, identidade):
    print(f"\nTESTE DE VIABILIDADE DOS EIXOS  (identidade: {identidade or 'nao declarada'})")
    print("=" * 70)
    mortos = []
    for e in eixos:
        q = montar_query(e["query"], identidade)
        _, total = card_mod.search(q, count_only=True)
        exigido = REGUA.get(e["janela"] or "", None)

        if exigido is None:
            veredito = "sem janela declarada — avalie manualmente"
        elif total >= exigido:
            veredito = f"VIAVEL (pool {total} >= {exigido})"
        elif total >= exigido * 0.4:
            veredito = (f"MARGINAL (pool {total} vs {exigido}) — nao vire eixo "
                        "proprio; absorva as cartas em outro eixo")
        else:
            veredito = f"INVIAVEL (pool {total} vs {exigido}) — mate o eixo agora"
            mortos.append(e["id"])

        print(f"\n  {e['id']}")
        print(f"    janela : {e['janela'] or '—'}")
        print(f"    pool   : {total} carta(s)")
        print(f"    {veredito}")
        print(f"    query  : {q}")

    if mortos:
        print("\n" + "=" * 70)
        print("EIXOS INVIAVEIS: " + ", ".join(mortos))
        print("Redistribua os slots ANTES de montar a lista. Registre a morte do")
        print("eixo no musa.md — nao apague, para nao redescobrir daqui a 6 meses.")
    print()
    return 0


def varredura(eixos, identidade, set_code):
    print(f"\nCANDIDATOS DO SET {set_code.upper()} POR EIXO")
    print("=" * 70)
    algum = False
    for e in eixos:
        q = montar_query(e["query"], identidade, set_code)
        resultados, total = card_mod.search(q)
        print(f"\n  {e['id']}  ({total} resultado(s))")
        if not resultados:
            print("    — nada novo")
            continue
        algum = True
        for c in resultados:
            print(f"    {c['nome']:<38} {c['custo']:<12} mv {c['mv']:g}")
    if not algum:
        print("\nNenhum candidato novo. Nada a fazer neste set.")
    print("\nVERIFIQUE cada candidato antes de incluir: pool nao e sinergia.\n")
    return 0


def main():
    p = argparse.ArgumentParser(description="Roda as queries dos eixos no Scryfall.")
    p.add_argument("musa", nargs="?", help="caminho do musa.md")
    p.add_argument("--todos", action="store_true", help="varre decks/*/musa.md")
    p.add_argument("--viabilidade", action="store_true")
    p.add_argument("--set", dest="set_code")
    args = p.parse_args()

    alvos = []
    if args.todos:
        alvos = sorted(Path("decks").glob("*/musa.md"))
        if not alvos:
            raise SystemExit("Nenhum decks/*/musa.md encontrado.")
    elif args.musa:
        alvos = [Path(args.musa)]
    else:
        p.print_help()
        return 2

    for alvo in alvos:
        eixos, identidade = ler_eixos(alvo)
        if not eixos:
            print(f"[{alvo}] nenhum eixo com query declarada — pulando.",
                  file=sys.stderr)
            continue
        print(f"\n### {alvo.parent.name}")
        if args.set_code:
            varredura(eixos, identidade, args.set_code)
        else:
            viabilidade(eixos, identidade)
    return 0


if __name__ == "__main__":
    sys.exit(main())
