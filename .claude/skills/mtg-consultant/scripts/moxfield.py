#!/usr/bin/env python3
"""
moxfield.py — ponte entre a lista de texto e o deck.yaml / pool.yaml.

Aceita dois formatos de entrada:

  1. Export cru do Moxfield        1 Sol Ring (LTC) 267
                                   1 Beast Within

  2. Lista anotada pelo usuario    1 Toph, the First Metalbender - Commander
                                   1 Arcane Signet - Ramp
                                   1 Bumi - Earthbend Engine

O rotulo depois de " - " (ou " | " ou " #") vira o campo 'eixo'. A CATEGORIA
nao e inferida aqui: eixo e categoria sao classificacoes diferentes, e a
categoria e derivada do oracle text pelo agente e confirmada pelo usuario.

O modo --pool le o MESMO formato e gera o pool.yaml da triagem: a lista de
cartas de interesse levantada no Scryfall/EDHREC ANTES de existir deck. La o
rotulo depois de " - " vira 'palpite' (hipotese de eixo), nao 'eixo'.

Uso:
    python3 moxfield.py --import lista.txt --deck decks/toph/deck.yaml \
        --commander "Toph, the First Metalbender"
    python3 moxfield.py --export decks/toph/deck.yaml > decks/toph/moxfield.txt
    python3 moxfield.py --pool triagem.txt --out decks/toph/pool.yaml
"""
import argparse
import re
import sys
from datetime import date
from pathlib import Path

import yaml

# "1 Nome (SET) 123 *F*" -> quantidade + nome
LINE = re.compile(r"^\s*(\d+)\s*x?\s+(.+?)\s*$", re.IGNORECASE)
FOIL = re.compile(r"\s*\*[^*]+\*\s*$")
SET_SUFFIX = re.compile(r"\s*\((?:[A-Za-z0-9]{2,6})\)\s*[\w\-]*\s*$")
SEPARATORS = (" - ", " | ", " #")
SECTION = re.compile(r"^\s*(?:sideboard|maybeboard|considering|commander)\s*:?\s*$",
                     re.IGNORECASE)


def parse_line(raw):
    """Devolve (nome, eixo) ou None se a linha nao for uma carta."""
    line = raw.split("//")[0].rstrip() if raw.strip().startswith("//") else raw.rstrip()
    if not line.strip() or SECTION.match(line):
        return None
    m = LINE.match(line)
    if not m:
        return None
    qtd, body = int(m.group(1)), m.group(2)

    eixo = None
    for sep in SEPARATORS:
        if sep in body:
            body, _, label = body.partition(sep)
            eixo = label.strip() or None
            break

    nome = SET_SUFFIX.sub("", FOIL.sub("", body)).strip()
    return (qtd, nome, eixo) if nome else None


def do_import(txt_path, deck_path, commander, slug, bracket, turno):
    with open(txt_path) as f:
        parsed = [p for p in (parse_line(l) for l in f) if p]

    if not parsed:
        raise SystemExit("Nenhuma carta reconhecida no arquivo.")

    existing = {}
    try:
        with open(deck_path) as f:
            existing = yaml.safe_load(f) or {}
    except FileNotFoundError:
        pass

    # preserva julgamento ja registrado (categoria/eixo/nota) das cartas que ficam
    keep = {c["nome"].lower(): c for c in (existing.get("cards") or [])}

    cards = []
    for qtd, nome, eixo in parsed:
        for _ in range(qtd):  # basicos repetidos viram entradas separadas
            prev = keep.get(nome.lower(), {})
            card = dict(prev) if prev else {"nome": nome}
            if eixo:
                if eixo.strip().lower() in ("commander", "comandante"):
                    card["categoria"] = ["Commander"]
                    card["eixo"] = None
                else:
                    card["eixo"] = eixo
            card.setdefault("categoria", None)
            card.setdefault("eixo", None)
            cards.append(card)

    deck = {
        "deck": slug or existing.get("deck") or "sem-slug",
        "schema": existing.get("schema", 4),
        "commander": commander or existing.get("commander"),
        "bracket_alvo": bracket or existing.get("bracket_alvo"),
        "turno_alvo": turno or existing.get("turno_alvo"),
        "musa": existing.get("musa", "musa.md"),
        "atualizado": date.today().isoformat(),
        "eixos": existing.get("eixos", []),
        "cards": cards,
        "descartadas": existing.get("descartadas", []),
    }

    with open(deck_path, "w") as f:
        yaml.safe_dump(deck, f, allow_unicode=True, sort_keys=False, width=100)

    rotuladas = sum(1 for c in cards if c.get("eixo"))
    print(f"{len(cards)} carta(s) importadas para {deck_path}")
    print(f"  com eixo ja anotado: {rotuladas}")
    print(f"  sem eixo:            {len(cards) - rotuladas}")
    print(f"\nProximo passo: python3 card.py --fill {deck_path}")


def do_pool(txt_path, pool_path):
    """Triagem -> pool.yaml. O rotulo apos " - " vira 'palpite', nao 'eixo'."""
    with open(txt_path) as f:
        parsed = [p for p in (parse_line(l) for l in f) if p]

    if not parsed:
        raise SystemExit("Nenhuma carta reconhecida no arquivo.")

    existing = {}
    try:
        with open(pool_path) as f:
            existing = yaml.safe_load(f) or {}
    except FileNotFoundError:
        pass

    # preserva julgamento ja registrado (palpite/nota) e os campos tecnicos
    keep = {c["nome"].lower(): c for c in (existing.get("cards") or [])}

    cards, vistos = [], set()
    for _, nome, palpite in parsed:
        if nome.lower() in vistos:      # pool e singleton por definicao
            continue
        vistos.add(nome.lower())
        card = dict(keep.get(nome.lower(), {})) or {"nome": nome}
        if palpite:
            card["palpite"] = palpite
        card.setdefault("palpite", None)
        card.setdefault("nota", None)
        cards.append(card)

    pool = {
        "pool": existing.get("pool") or Path(pool_path).parent.name,
        "atualizado": date.today().isoformat(),
        "cards": cards,
    }

    with open(pool_path, "w") as f:
        yaml.safe_dump(pool, f, allow_unicode=True, sort_keys=False, width=100)

    com_palpite = sum(1 for c in cards if c.get("palpite"))
    print(f"{len(cards)} carta(s) na triagem -> {pool_path}")
    print(f"  com palpite de eixo: {com_palpite}")
    print(f"\nProximo passo: python3 card.py --fill {pool_path}")
    print("Lembre: palpite e hipotese a testar, nao rotulo. Carta do pool passa")
    print("pelo Teste das 3 Perguntas igual a qualquer outra.")


def do_export(deck_path):
    with open(deck_path) as f:
        deck = yaml.safe_load(f) or {}
    commander = (deck.get("commander") or "").lower()
    linhas, cmd = [], None
    for c in deck.get("cards") or []:
        nome = c["nome"]
        cat = c.get("categoria")
        cats = cat if isinstance(cat, (list, tuple)) else [cat]
        eh_cmd = any(str(x).strip().lower() in ("commander", "comandante")
                     for x in cats if x)
        if nome.lower() == commander or eh_cmd:
            cmd = nome
            continue
        linhas.append(f"1 {nome}")
    out = []
    if cmd:
        out += ["Commander", f"1 {cmd}", ""]
    out += ["Deck"] + sorted(linhas)
    considerando = [c["nome"] for c in (deck.get("considerando") or [])
                    if isinstance(c, dict) and c.get("nome")]
    if considerando:
        out += ["", "Considering"] + sorted(f"1 {n}" for n in considerando)
    print("\n".join(out))


def main():
    p = argparse.ArgumentParser(description="Moxfield <-> deck.yaml")
    p.add_argument("--import", dest="imp", metavar="LISTA.TXT")
    p.add_argument("--export", metavar="DECK_YAML")
    p.add_argument("--pool", metavar="TRIAGEM.TXT")
    p.add_argument("--out", metavar="POOL_YAML", help="destino do --pool")
    p.add_argument("--deck", metavar="DECK_YAML", help="destino do --import")
    p.add_argument("--commander")
    p.add_argument("--slug")
    p.add_argument("--bracket", type=int)
    p.add_argument("--turno", type=int)
    args = p.parse_args()

    if args.export:
        return do_export(args.export)
    if args.pool:
        if not args.out:
            raise SystemExit("--pool exige --out")
        return do_pool(args.pool, args.out)
    if args.imp:
        if not args.deck:
            raise SystemExit("--import exige --deck")
        return do_import(args.imp, args.deck, args.commander, args.slug,
                         args.bracket, args.turno)
    p.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
