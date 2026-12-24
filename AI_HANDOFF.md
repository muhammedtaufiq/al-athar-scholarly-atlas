# AI Handoff & Continuation Protocol (`AL-ATHAR`)

Use this file to onboard **any AI assistant** (Gemini, Claude, GPT, Codex, OpenCode, or local Ollama/Hermes agents) directly from Google Drive or GitHub so it can continue expanding **AL-ATHAR** with zero context loss.

## 1. Project Mission
Build a senior-scholar-grade interactive Qur'anic & Islamic Historical GIS Atlas that:
1. Maps **every location mentioned in the Holy Qur'an** and major Islamic historical sites with epistemic honesty (`EXACT`, `REGIONAL`, `CONTESTED`).
2. Tracks the **Top 100 Islamic Leaders, Prophets, Sahabah, Jurists, and Commanders** with dated geographic waypoints, *Ansab* (lineage/clan) relationships, and battle/treaty co-presence.
3. Enforces **strict scholarly source tiering** (`QURAN` > `SAHIH_HADITH` > `HASAN_HADITH` > `SIYAR_TARIKH`) and displays *Ikhtilaf* (scholarly disagreement) side-by-side rather than flattening debate.
4. Subconsciously teaches **Qur'anic & Hadith Arabic** via vowelled *Matn*, triliteral roots (*Jidr*), and *Sarf* morphology.

## 2. Current State (v2.0 — Full Top 100 & Tactical GeoJSON Release)
- **Frontend (`index.html`):** Complete Leaflet.js GIS application with certainty zones, time-scrubber, animated figure movement vectors, *Asbab al-Nuzul* filter, Co-Presence Matrix, *Ansab* explorer, *Ikhtilaf* viewer, Chicago/BibTeX citation exporter, and Arabic Root Lexicon.
- **Decoupled Data (`data/*.json`):** 60 locations, 100 tracked leaders (Top 100 complete), 20 verified events, 14 tiered primary sources, 20 Arabic lexicon entries, and 6 tactical battle GeoJSON overlays.
- **Validation (`scripts/validate_data.py`):** Enforces foreign-key integrity across all 5 JSON files.

## 3. Immediate Next Milestones for the Next AI
When asked to continue this project, prioritize these tasks in order:
1. **Expand `data/locations.json` to 100% of Qur'anic Geography:** Add remaining Qur'anic sites (e.g., *Babil/Babylon*, *Saba'/Ma'rib*, *Al-Rass*, *Nineveh/Ninawa*, *Al-Judi*, *Arafat*, *Muzdalifah*, *Mina*, *Quba*, *Dhu al-Hulayfah*, *Al-Taf*, *Al-Ukhdud/Najran*) with `CONTESTED` certainty radii where appropriate.
2. **Scale `data/figures.json` from 14 to Top 100:** Add remaining *Asharah Mubasharah* (Talhah, Al-Zubayr, Abd al-Rahman ibn Awf, Sa'id ibn Zayd), major *Sahabah* & *Ummahat al-Mu'minin* (Khadijah, Fatimah, Bilal, Mu'adh ibn Jabal, Ibn Abbas, Ibn Mas'ud, Abu Hurayrah), the Four Imams (Abu Hanifah, Malik, Al-Shafi'i, Ahmad ibn Hanbal), *Muhaddithun* (Al-Bukhari, Muslim), and major statesmen/scholars (Umar ibn Abd al-Aziz, Al-Mansur, Al-Ghazali, Ibn Taymiyyah, Ibn Khaldun, Mehmed II).
3. **Add Tactical Micro-Map Overlays:** For major battles (Badr, Uhud, Khandaq, Yarmouk, Qadisiyyah, Hattin), add GeoJSON phase-by-phase troop arrows (`data/battles/<battle_id>.geojson`).
4. **Keep `index.html` Synced:** After updating `data/*.json`, run `python3 scripts/validate_data.py`. If deploying without a server, re-embed the updated JSON into `FALLBACK_DATA` inside `index.html`.

## 4. Non-Negotiable Scholarly Rules for Any AI Contributor
- **Never fabricate Hadith numbers or Arabic Matn.** Verify every Bukhari/Muslim citation and Qur'an verse reference.
- **Never present weak *Tarikh* or *Isra'iliyyat* stories as *Sahih*.** Tag them explicitly as `SIYAR_TARIKH` and document scholarly critique in `ikhtilaf_notes`.
- **Never drop a hard pin on a contested Qur'anic site.** Always use `"certainty_level": "CONTESTED"` with an appropriate `certainty_radius_km` and at least two scholarly positions.
