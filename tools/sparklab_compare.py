#!/usr/bin/env python3
"""Run SparkLab deck scenarios against Spirit's DeckValidator and report differences.

    python3 tools/sparklab_compare.py [--root ../SparkLab-TCG-engine] [--verbose]

The core's answer is the scenario's [expect] block (the core passes every scenario;
the script re-checks with `sparklab run` when the binary is built). Spirit's answer
is its format-independent DeckValidator output, mapped to the core's failure types.

Only failure types Spirit can express are compared (exact_size, max_duplicates,
unknown_card). Others are listed as core-only. Spirit's "must contain a Basic
Pokemon" check has no core counterpart and is listed as spirit-only.
Exit code: 0 always when the report ran (differences are the output); 2 on bad usage.
"""
import argparse
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from spirit.game.attributes import AttrID, CardType, PokemonStage  # noqa: E402
from spirit.game.decks.validation import DeckValidator  # noqa: E402

COMPARABLE = {"exact_size", "max_duplicates", "unknown_card", "no_basic_pokemon"}


class FakeCard:
    """The slice of Spirit's card interface the validator reads."""

    def __init__(self, spec):
        self.guid = spec["id"]
        self.display_name = spec["name"]
        sub = spec.get("subtypes", [])
        sup = spec["supertype"]
        self.attrs = {
            AttrID.CARD_TYPE: {"pokemon": CardType.POKEMON, "trainer": CardType.TRAINER,
                               "energy": CardType.ENERGY}[sup].value,
            AttrID.IS_SPECIAL_ENERGY: sup == "energy" and "basic_energy" not in sub,
        }
        if "v_union" in sub:
            # Spirit models each V-UNION piece as a LEGEND_HALF card with its own number.
            self.attrs[AttrID.CARD_TYPE] = CardType.LEGEND_HALF.value
            self.attrs[AttrID.STAGE] = PokemonStage.VUNION.value
            self.attrs[AttrID.COLLECTOR_NUMBER] = spec["id"]
        elif sup == "pokemon":
            self.attrs[AttrID.STAGE] = (PokemonStage.BASIC if "basic" in sub
                                        else PokemonStage.STAGE1).value

    def get_attribute_value(self, attr, default=None):
        return self.attrs.get(attr, default)


class FakeRegistry:
    def __init__(self, pack_file):
        cards = tomllib.loads(pack_file.read_text())["card"]
        self.cards = [FakeCard(c) for c in cards]
        self.cards_by_guid = {c.guid.lower(): c for c in self.cards}


def spirit_failures(deck, registry):
    guids = [g for g, n in deck.items() for _ in range(n)]
    v = DeckValidator({"deckID": "x", "piles": {"deck": guids}}, card_registry=registry)
    out = []
    for d in v.base_failures():
        text, kind = d["explanation"]["id"], d["failureType"]
        if kind == "ExactSize":
            out.append({"type": "exact_size", "actual": int(re.search(r"has (\d+)", text).group(1))})
        elif kind == "MaxDuplicates":
            names = text.split("name: ", 1)[1].rstrip(".").split(", ")
            out += [{"type": "max_duplicates", "name": n} for n in names]
        elif kind == "MustContain":
            out.append({"type": "no_basic_pokemon"})
        elif kind == "MustNotContain":
            out += [{"type": "unknown_card", "id": g} for g in d["offendingArchetypeIDs"]]
        else:
            out.append({"type": "spirit_only:" + kind})
    return out


def core_view(failures):
    keep = []
    for f in failures:
        if f["type"] == "exact_size":
            keep.append({"type": "exact_size", "actual": f["actual"]})
        elif f["type"] == "max_duplicates":
            keep.append({"type": "max_duplicates", "name": f["name"]})
        elif f["type"] == "unknown_card":
            keep.append({"type": "unknown_card", "id": f["id"]})
        elif f["type"] == "no_basic_pokemon":
            keep.append({"type": "no_basic_pokemon"})
    return keep


def key(f):
    return tuple(sorted(f.items()))


def compare(scenario, root):
    given = scenario["given"]
    expected = scenario["expect"]["failures"]
    reg = FakeRegistry(root / "packs" / given["pack"] / "cards.toml")
    deck = given["deck"]
    # Spirit treats unknown ids as missing cards in the same way the core reports them.
    got = spirit_failures(deck, reg)
    core_only = sorted({f["type"] for f in expected if f["type"] not in COMPARABLE})
    spirit_only = sorted(f["type"] for f in got if f["type"].startswith("spirit_only:"))
    a = {key(f) for f in core_view(expected)}
    b = {key(f) for f in got if not f["type"].startswith("spirit_only:")}
    return {"agree": a == b, "core": sorted(a), "spirit": sorted(b),
            "core_only": core_only, "spirit_only": spirit_only}


def core_check(root, files):
    exe = root / "target" / "debug" / "sparklab"
    if not exe.exists():
        return "core not rechecked (no target/debug/sparklab)"
    r = subprocess.run([str(exe), "run", "--root", str(root), *map(str, files)],
                       capture_output=True, text=True)
    return "core: " + r.stdout.strip().splitlines()[-1]


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--root", default=str(REPO.parent / "SparkLab-TCG-engine"))
    p.add_argument("--verbose", action="store_true")
    args = p.parse_args(argv)
    root = Path(args.root)
    files = sorted((root / "scenarios" / "deck").glob("*.toml"))
    if not files:
        print(f"no scenarios under {root}/scenarios/deck", file=sys.stderr)
        return 2
    same = diff = 0
    for f in files:
        sc = tomllib.loads(f.read_text())
        r = compare(sc, root)
        notes = []
        if r["core_only"]:
            notes.append("core-only: " + ", ".join(r["core_only"]))
        if r["spirit_only"]:
            notes.append("spirit-only: " + ", ".join(s.split(":")[1] for s in r["spirit_only"]))
        ruleset = sc["given"]["ruleset"]
        status = "AGREE" if r["agree"] else "DIFFER"
        same, diff = same + r["agree"], diff + (not r["agree"])
        print(f"{status:6} {f.name}  [{ruleset}]" + (f"  ({'; '.join(notes)})" if notes else ""))
        if not r["agree"] or args.verbose:
            print(f"       core:   {r['core']}\n       spirit: {r['spirit']}")
    print(f"\n{same} agree, {diff} differ ({len(files)} scenarios). {core_check(root, files)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
