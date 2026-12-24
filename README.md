# AL-ATHAR — Scholarly Qur'anic & Islamic Historical GIS Atlas

**AL-ATHAR** is an open, research-grade interactive atlas and spatiotemporal knowledge graph spanning the life of the Prophet Muhammad (ﷺ), the Rashidun Caliphate, Qur'anic geography, and the Top 100 figures of Islamic history.

Designed for **senior scholars, researchers, educators, and non-native Arabic learners**, it pairs real GIS cartography with strict epistemic honesty (*Tahqiq* & *Ikhtilaf*) and subconscious Qur'anic Arabic root acquisition.

## Key Capabilities
- **Real GIS Cartography (Leaflet.js):** Interactive map of Qur'anic & historical locations with explicit **Epistemic Certainty Zones** (`EXACT` pins vs. `REGIONAL` & `CONTESTED` shaded uncertainty radii).
- **Time-Scrubber & Animated Figure Trajectories:** Track major leaders (Prophet Muhammad ﷺ, Abu Bakr, Umar, Uthman, Ali, Khalid ibn al-Walid, Amr ibn al-As, Sa'd ibn Abi Waqqas, Salahuddin, Tariq ibn Ziyad, etc.) chronologically across the map.
- ***Asbab al-Nuzul* Overlay:** Toggle Qur'anic revelation anchors directly onto geographic sites.
- **Scholarly Trust Layer (*Tahqiq* & *Ikhtilaf*):**
  - Explicit **Source Tiering** (`QURAN`, `SAHIH_HADITH`, `HASAN_HADITH`, `SIYAR_TARIKH`).
  - Side-by-side ***Ikhtilaf* (Disagreement)** panels for contested dates, locations, or historical reports.
  - One-click **Chicago & BibTeX** academic citation export.
- **Interactive *Ansab* (Lineage) & Co-Presence Matrix:** Inspect tribal/clan ties and see every tracked figure present at any battle or treaty.
- **Subconscious Arabic Lexicon & Recall:** Vowelled Arabic *Matn*, triliteral roots (*Jidr*), morphological form (*Sarf*), and active recall quizzes.

## Repository Structure
```text
al-athar-scholarly-atlas/
├── index.html                    # Full interactive GIS Atlas (works standalone or via HTTP server)
├── data/
│   ├── locations.json            # Qur'anic & historical sites with certainty radii & ikhtilaf
│   ├── figures.json              # Top 100 roster (seed of 14+) with nasab & dated waypoints
│   ├── events.json               # Chronological events with co-presence & source links
│   ├── sources.json              # Tiered primary sources with vowelled Arabic matn & BibTeX
│   └── lexicon.json              # Qur'anic/Hadith Arabic root & morphology vault
├── scripts/
│   └── validate_data.py          # Referential integrity & schema validator
├── .github/workflows/
│   └── deploy.yml                # Automated validation + GitHub Pages deployment
├── AI_HANDOFF.md                 # Complete briefing for continuing development with any AI
├── ARCHITECTURE.md               # Formal JSON schema & scholarly standards
├── CONTRIBUTING.md               # Scholarly verification & PR guidelines
└── LICENSE                       # MIT (Code) / CC BY-SA 4.0 (Scholarly Dataset)
```

## Quick Start (Local & GitHub Deployment)

### 1. Run Locally
Because `index.html` embeds a fallback dataset **and** automatically fetches `./data/*.json` when served over HTTP, you can either double-click `index.html` directly or run a local server:
```bash
python3 scripts/validate_data.py
python3 -m http.server 8080
# Open http://localhost:8080
```

### 2. Push to GitHub & Auto-Deploy (GitHub Pages or Cloudflare Pages)
```bash
git init
git add .
git commit -m "feat: initialize AL-ATHAR scholarly GIS atlas and knowledge graph"
git branch -M main
git remote add origin https://github.com/<your-username>/al-athar-scholarly-atlas.git
git push -u origin main
```
- **GitHub Pages:** Go to **Settings → Pages → Source: GitHub Actions**. The included `.github/workflows/deploy.yml` validates all JSON data and publishes automatically on every push to `main`.
- **Cloudflare Pages:** Connect the GitHub repo with Build Command `python3 scripts/validate_data.py` and Output Directory `.` (root).
