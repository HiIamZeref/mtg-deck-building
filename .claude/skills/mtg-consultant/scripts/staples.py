#!/usr/bin/env python3
"""
staples.py — indice invertido de cartas repetidas entre decks (Principio 7).

Repetir ou nao e decisao do usuario. A repeticao nunca e motivo para deixar de
recomendar uma carta: ela e um aviso que acompanha a recomendacao.

Por isso este script RELATA, nao julga. Cartas listadas em decks/repeticoes-ok.md
saem do relatorio geral, mas continuam aparecendo em --onde.

O relatorio geral so lista cartas que ja estao em 2+ decks. Para saber se uma
carta candidata existe em algum deck (mesmo em um so), use --onde.

Uso:
    python3 staples.py                    # imprime
    python3 staples.py -o decks/staples.md
    python3 staples.py --onde "Blasphemous Act" "Mystic Remora"
"""
import argparse
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ACEITAS = Path("decks/repeticoes-ok.md")

# Basicos repetem em todo deck por definicao — reportar seria ruido puro.
BASICOS = {
    "plains", "island", "swamp", "mountain", "forest", "wastes",
    "snow-covered plains", "snow-covered island", "snow-covered swamp",
    "snow-covered mountain", "snow-covered forest",
}


def ler_aceitas():
    if not ACEITAS.exists():
        return set()
    nomes = set()
    for linha in ACEITAS.read_text().splitlines():
        linha = linha.strip()
        if linha.startswith(("-", "*")):
            nome = linha.lstrip("-* ").split("—")[0].split(" - ")[0].strip()
            if nome:
                nomes.add(nome.lower())
    return nomes


def coletar():
    indice = defaultdict(list)
    decks = 0
    for path in sorted(Path("decks").glob("*/deck.yaml")):
        data = yaml.safe_load(path.read_text()) or {}
        slug = data.get("deck") or path.parent.name
        decks += 1
        vistos = set()
        for c in data.get("cards") or []:
            nome = c.get("nome")
            if not nome or nome.lower() in vistos or nome.lower() in BASICOS:
                continue
            vistos.add(nome.lower())
            indice[nome].append(slug)
    return indice, decks


def render(indice, total_decks, aceitas):
    repetidas = {
        nome: decks for nome, decks in indice.items()
        if len(decks) > 1 and nome.lower() not in aceitas
    }
    linhas = ["# Cartas repetidas entre decks", ""]
    linhas.append(f"Gerado por `staples.py` a partir de {total_decks} deck(s).")
    linhas.append("")

    if total_decks < 2:
        linhas += [
            "Menos de dois decks registrados — sem dados para comparar ainda.",
            "Este relatorio so passa a dizer algo util a partir de 3-4 decks.",
        ]
        return "\n".join(linhas)

    if not repetidas:
        linhas.append("Nenhuma repeticao fora das ja aceitas.")
        return "\n".join(linhas)

    linhas += [
        "Estar nesta lista nao impede a recomendacao: sugira a carta e avise em",
        "quais decks ela ja esta. Quem decide repetir e o usuario; repeticao",
        "aceita vai para `repeticoes-ok.md`.",
        "",
        "| Carta | Decks | Onde |",
        "|---|---|---|",
    ]
    for nome, decks in sorted(repetidas.items(),
                              key=lambda kv: (-len(kv[1]), kv[0])):
        linhas.append(f"| {nome} | {len(decks)} | {', '.join(sorted(decks))} |")

    if aceitas:
        linhas += ["", "## Repeticoes ja aceitas (fora do relatorio)", ""]
        linhas += [f"- {n}" for n in sorted(aceitas)]
    return "\n".join(linhas)


def faces(nome):
    """Nome completo + cada face, para 'A' casar com 'A // B' e vice-versa."""
    nome = nome.lower().strip()
    return {nome} | {f.strip() for f in nome.split("//")}


def onde(nomes, indice, aceitas):
    linhas = []
    for nome in nomes:
        alvo = faces(nome)
        decks = sorted({d for n, ds in indice.items() if faces(n) & alvo
                        for d in ds})
        texto = f"ja esta em: {', '.join(decks)}" if decks else "em nenhum deck"
        if decks and alvo & aceitas:
            texto += " (repeticao ja aceita)"
        linhas.append(f"{nome} — {texto}")
    return "\n".join(linhas)


def main():
    p = argparse.ArgumentParser(description="Indice invertido de staples.")
    p.add_argument("-o", "--output")
    p.add_argument("--onde", nargs="+", metavar="CARTA",
                   help="mostra em quais decks cada carta ja esta")
    args = p.parse_args()

    if not Path("decks").is_dir():
        raise SystemExit("Rode a partir da raiz do repo (precisa de decks/).")

    indice, total = coletar()
    if args.onde:
        print(onde(args.onde, indice, ler_aceitas()))
        return 0
    texto = render(indice, total, ler_aceitas())
    if args.output:
        Path(args.output).write_text(texto + "\n")
        print(f"Escrito em {args.output}")
    else:
        print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
