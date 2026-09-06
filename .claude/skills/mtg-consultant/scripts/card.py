#!/usr/bin/env python3
"""
card.py — busca canonica de cartas no Scryfall.

REGRA DA SKILL: nenhuma afirmacao sobre efeito de carta sem passar por aqui,
salvo se a carta ja estiver no deck.yaml com oracle preenchido.

Uso:
    python3 card.py "Sol Ring"                     # uma carta, saida legivel
    python3 card.py --json "Sol Ring" "Beast Within"
    python3 card.py --fill decks/sauron/deck.yaml  # preenche campos tecnicos faltantes
    python3 card.py --search 'o:"amass" id:ubr' --count
    python3 card.py --self-test                    # valida parsing sem rede
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date

API = "https://api.scryfall.com"
UA = "mtg-consultant-skill/3.0"
DELAY = 0.1  # etiqueta pedida pelo Scryfall entre requisicoes
COLLECTION_BATCH = 75  # limite do endpoint /cards/collection


# ----------------------------------------------------------------- transporte

def _request(path, payload=None):
    url = f"{API}{path}"
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        headers={"User-Agent": UA, "Accept": "application/json",
                 **({"Content-Type": "application/json"} if data else {})},
    )
    time.sleep(DELAY)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        try:
            detail = json.loads(body).get("details", body)
        except json.JSONDecodeError:
            detail = body
        raise SystemExit(f"Scryfall HTTP {e.code}: {detail}")
    except urllib.error.URLError as e:
        raise SystemExit(
            f"Falha de rede ao acessar o Scryfall: {e.reason}\n"
            "Verifique conexao. Nao invente o texto da carta."
        )


# ------------------------------------------------------------------- extracao

def extract(card):
    """Reduz o JSON do Scryfall aos campos que o deck.yaml usa."""
    faces = card.get("card_faces") or []
    type_line = card.get("type_line") or (faces[0].get("type_line", "") if faces else "")

    if "oracle_text" in card:
        oracle = card["oracle_text"]
    elif faces:
        oracle = "\n//\n".join(f.get("oracle_text", "") for f in faces)
    else:
        oracle = ""

    mana_cost = card.get("mana_cost")
    if mana_cost is None and faces:
        mana_cost = faces[0].get("mana_cost", "")

    layout = card.get("layout", "")
    is_land = "Land" in type_line
    # MDFC: marca que ALGUMA face e terreno (campo tecnico). Em que categorias
    # a carta conta e julgamento humano — ver proportions.md secao 7.
    is_mdfc_land = layout == "modal_dfc" and any(
        "Land" in f.get("type_line", "") for f in faces
    )

    return {
        "nome": card.get("name", ""),
        "mv": card.get("cmc", 0),
        "custo": mana_cost or "",
        "cores": card.get("color_identity", []),
        "tipo": type_line,
        "oracle": oracle,
        "layout": layout,
        "terreno": is_land or is_mdfc_land,
        "mdfc": is_mdfc_land,
        "game_changer": bool(card.get("game_changer", False)),
        "scryfall_uri": card.get("scryfall_uri", ""),
        "fetched": date.today().isoformat(),
    }


# -------------------------------------------------------------------- buscas

def fetch_named(name):
    q = urllib.parse.urlencode({"exact": name})
    return extract(_request(f"/cards/named?{q}"))


def fetch_many(names):
    """Busca em lote via /cards/collection (ate 75 por requisicao)."""
    found, missing = [], []
    for i in range(0, len(names), COLLECTION_BATCH):
        chunk = names[i:i + COLLECTION_BATCH]
        payload = {"identifiers": [{"name": n} for n in chunk]}
        data = _request("/cards/collection", payload)
        found.extend(extract(c) for c in data.get("data", []))
        missing.extend(
            ident.get("name", "?") for ident in data.get("not_found", [])
        )
    return found, missing


def search(query, count_only=False, limit=175):
    """Busca por query Scryfall. Usado pelo teste de viabilidade e pelo scan.py."""
    results, page, total = [], 1, None
    while True:
        q = urllib.parse.urlencode({"q": query, "page": page,
                                    "unique": "cards", "order": "name"})
        try:
            data = _request(f"/cards/search?{q}")
        except SystemExit as e:
            if "404" in str(e):  # zero resultados
                return [], 0
            raise
        total = data.get("total_cards", 0)
        if count_only:
            return [], total
        results.extend(extract(c) for c in data["data"])
        if not data.get("has_more") or len(results) >= limit:
            break
        page += 1
    return results[:limit], total


# ------------------------------------------------------------- modo --fill

def fill_deck(path):
    """Preenche campos tecnicos das cartas do deck.yaml que ainda nao os tem.

    Nunca sobrescreve 'categoria', 'eixo' ou 'nota' — esses sao julgamento
    humano. So preenche o que vem do Scryfall.
    """
    import yaml

    with open(path) as f:
        deck = yaml.safe_load(f) or {}

    cards = deck.get("cards") or []
    pending = [c["nome"] for c in cards if not c.get("oracle")]
    if not pending:
        print("Nada a preencher — todas as cartas ja tem oracle text.")
        return 0

    print(f"Buscando {len(pending)} carta(s) no Scryfall...", file=sys.stderr)
    found, missing = fetch_many(pending)
    by_name = {c["nome"].lower(): c for c in found}
    # tambem indexa pela face frontal, para MDFC/split escritos so com um lado
    for c in found:
        by_name.setdefault(c["nome"].split(" //")[0].lower(), c)

    filled = 0
    for card in cards:
        if card.get("oracle"):
            continue
        data = by_name.get(card["nome"].lower())
        if not data:
            continue
        for key, value in data.items():
            if key == "nome":
                card["nome"] = value  # normaliza para o nome canonico
            else:
                card.setdefault(key, value) if key in card else card.update({key: value})
        filled += 1

    with open(path, "w") as f:
        yaml.safe_dump(deck, f, allow_unicode=True, sort_keys=False, width=100)

    print(f"Preenchidas {filled} carta(s).")
    if missing:
        print(f"NAO ENCONTRADAS ({len(missing)}) — confira a grafia:", file=sys.stderr)
        for name in missing:
            print(f"  - {name}", file=sys.stderr)
        return 1
    return 0


# ---------------------------------------------------------------- self-test

SAMPLE = {
    "name": "Beast Within", "cmc": 3.0, "mana_cost": "{2}{G}",
    "color_identity": ["G"], "type_line": "Instant", "layout": "normal",
    "oracle_text": "Destroy target permanent. Its controller creates a 3/3 "
                   "green Beast creature token.",
    "game_changer": False, "scryfall_uri": "https://scryfall.com/card/x",
}
SAMPLE_MDFC = {
    "name": "Agadeem's Awakening // Agadeem, the Undercrypt", "cmc": 6.0,
    "color_identity": ["B"], "layout": "modal_dfc",
    "type_line": "Sorcery // Land", "scryfall_uri": "",
    "card_faces": [
        {"type_line": "Sorcery", "mana_cost": "{X}{B}{B}{B}",
         "oracle_text": "Return from your graveyard..."},
        {"type_line": "Land", "mana_cost": "", "oracle_text": "enters tapped..."},
    ],
}


def self_test():
    ok = True
    a = extract(SAMPLE)
    checks = [
        ("nome", a["nome"] == "Beast Within"),
        ("mv", a["mv"] == 3.0),
        ("nao e terreno", a["terreno"] is False),
        ("oracle preenchido", "Destroy target permanent" in a["oracle"]),
    ]
    b = extract(SAMPLE_MDFC)
    checks += [
        ("MDFC conta como terreno", b["terreno"] is True),
        ("MDFC sinalizado", b["mdfc"] is True),
        ("oracle das duas faces", "//" in b["oracle"]),
    ]
    for label, passed in checks:
        print(f"  {'ok  ' if passed else 'FALHA'} {label}")
        ok &= passed
    print("\nParsing validado." if ok else "\nHa falhas no parsing.")
    print("A chamada de rede ao Scryfall so e exercitada em uso real.")
    return 0 if ok else 1


# --------------------------------------------------------------------- cli

def render(card):
    cores = "".join(card["cores"]) or "incolor"
    flags = []
    if card["game_changer"]:
        flags.append("GAME CHANGER")
    if card["mdfc"]:
        flags.append("MDFC (conta como terreno)")
    head = f"{card['nome']}  {card['custo']}  [mv {card['mv']:g}]  ({cores})"
    out = [head, card["tipo"]]
    if flags:
        out.append(" | ".join(flags))
    out.append("")
    out.append(card["oracle"] or "(sem texto)")
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description="Busca canonica de cartas no Scryfall.")
    p.add_argument("nomes", nargs="*", help="nomes exatos de cartas")
    p.add_argument("--json", action="store_true", help="saida em JSON")
    p.add_argument("--fill", metavar="DECK_YAML",
                   help="preenche campos tecnicos faltantes de um deck.yaml")
    p.add_argument("--search", metavar="QUERY", help="busca por query Scryfall")
    p.add_argument("--count", action="store_true",
                   help="com --search, retorna so a contagem (teste de viabilidade)")
    p.add_argument("--self-test", action="store_true",
                   help="valida o parsing sem acessar a rede")
    args = p.parse_args()

    if args.self_test:
        return self_test()

    if args.fill:
        return fill_deck(args.fill)

    if args.search:
        results, total = search(args.search, count_only=args.count)
        if args.count:
            print(f"{total} carta(s) para: {args.search}")
            return 0
        if args.json:
            print(json.dumps(results, ensure_ascii=False, indent=2))
        else:
            print(f"{total} resultado(s); exibindo {len(results)}:\n")
            for c in results:
                print(f"  {c['nome']:<38} {c['custo']:<12} {c['tipo']}")
        return 0

    if not args.nomes:
        p.print_help()
        return 2

    if len(args.nomes) == 1:
        cards, missing = [fetch_named(args.nomes[0])], []
    else:
        cards, missing = fetch_many(args.nomes)

    if args.json:
        print(json.dumps(cards, ensure_ascii=False, indent=2))
    else:
        print("\n\n".join(render(c) for c in cards))
    if missing:
        print(f"\nNAO ENCONTRADAS: {', '.join(missing)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
