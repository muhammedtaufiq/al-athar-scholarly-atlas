#!/usr/bin/env python3
"""
AL-ATHAR Knowledge Graph Validator
Verifies JSON integrity, foreign-key references, epistemic certainty enums,
and coordinate ranges before every GitHub commit or CI deploy.
"""
import json
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

VALID_CERTAINTY = {"EXACT", "REGIONAL", "CONTESTED"}
VALID_TIERS = {"QURAN", "SAHIH_HADITH", "HASAN_HADITH", "SIYAR_TARIKH"}


def load(filename):
    with open(DATA_DIR / filename, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    errors = []
    locations = load("locations.json")
    figures = load("figures.json")
    events = load("events.json")
    sources = load("sources.json")
    lexicon = load("lexicon.json")

    loc_ids = {l["id"] for l in locations}
    fig_ids = {f["id"] for f in figures}
    src_ids = {s["id"] for s in sources}
    evt_ids = {e["id"] for e in events}

    for loc in locations:
        if loc["certainty_level"] not in VALID_CERTAINTY:
            errors.append(f"Invalid certainty_level in {loc['id']}: {loc['certainty_level']}")
        lat, lon = loc["coords"]
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            errors.append(f"Invalid coords in {loc['id']}: {loc['coords']}")

    for fig in figures:
        for wp in fig.get("waypoints", []):
            if wp["location_id"] not in loc_ids:
                errors.append(f"Figure {fig['id']} references missing location {wp['location_id']}")
        for link in fig.get("lineage_links", []):
            if link["target_id"] not in fig_ids:
                errors.append(f"Figure {fig['id']} lineage link references missing figure {link['target_id']}")

    for src in sources:
        if src["grading_tier"] not in VALID_TIERS:
            errors.append(f"Invalid grading_tier in {src['id']}: {src['grading_tier']}")

    for evt in events:
        if evt["location_id"] not in loc_ids:
            errors.append(f"Event {evt['id']} references missing location {evt['location_id']}")
        for p in evt.get("participants", []):
            if p["figure_id"] not in fig_ids:
                errors.append(f"Event {evt['id']} references missing figure {p['figure_id']}")
        for sid in evt.get("source_ids", []):
            if sid not in src_ids:
                errors.append(f"Event {evt['id']} references missing source {sid}")

    for term in lexicon:
        for eid in term.get("linked_events", []):
            if eid not in evt_ids:
                errors.append(f"Lexicon {term['id']} references missing event {eid}")

    battles_dir = DATA_DIR / "battles"
    battle_count = 0
    if battles_dir.exists():
        for bfile in sorted(battles_dir.glob("*.geojson")):
            bdata = json.loads(bfile.read_text(encoding="utf-8"))
            if not bdata.get("features"):
                errors.append(f"Battle GeoJSON {bfile.name} has no features")
            battle_count += 1

    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    print(
        f"VALIDATION PASSED: {len(locations)} locations, {len(figures)} figures, "
        f"{len(events)} events, {len(sources)} sources, {len(lexicon)} lexicon terms, {battle_count} tactical battle GeoJSONs."
    )


if __name__ == "__main__":
    main()
