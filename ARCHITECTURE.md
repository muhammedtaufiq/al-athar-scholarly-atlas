# Architecture & Knowledge Graph Schema

AL-ATHAR decouples its **scholarly dataset** (`data/*.json`) from the **presentation layer** (`index.html`).

## Entity-Relationship Model
1. `locations.json` — Spatial anchors (`id`, `name`, `arabic_name`, `classical_aliases[]`, `coords: [lat, lon]`, `certainty_level: EXACT|REGIONAL|CONTESTED`, `certainty_radius_km`, `quran_refs[]`, `asbab_al_nuzul`, `ikhtilaf_notes[]`).
2. `figures.json` — Historical actors (`id`, `name`, `arabic_name`, `kunya`, `clan`, `tabaqah`, `birth_year`, `death_year`, `nasab_parent_id`, `lineage_links[]`, `waypoints[{year, location_id, role}]`).
3. `events.json` — Temporal nodes (`id`, `title`, `hijri_date`, `gregorian_year`, `date_variance`, `location_id`, `participants[{figure_id, role}]`, `source_ids[]`, `ikhtilaf_notes[]`).
4. `sources.json` — Evidentiary layer (`id`, `grading_tier: QURAN|SAHIH_HADITH|HASAN_HADITH|SIYAR_TARIKH`, `work_title`, `author`, `reference`, `arabic_matn`, `translation`, `chicago_citation`, `bibtex`).
5. `lexicon.json` — Linguistic layer (`id`, `term_vowelled`, `transliteration`, `root`, `sarf_form`, `classical_def`, `quran_occurrences[]`, `linked_events[]`).

## Epistemic Certainty Visualization
- **EXACT:** Solid gold/emerald pinpoint marker (verified archaeological/continuous historical site).
- **REGIONAL:** Dashed amber circle representing a known valley, oasis belt, or historical district.
- **CONTESTED:** Translucent crimson/indigo uncertainty zone opening a side-by-side *Ikhtilaf* comparison modal.
