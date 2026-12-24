# Contributing to AL-ATHAR

We welcome contributions from historians, Islamic studies scholars, Arabic linguists, and GIS developers.

## Scholarly Verification Checklist
Before opening a Pull Request:
1. Run `python3 scripts/validate_data.py` and confirm zero errors.
2. Assign the accurate `grading_tier` (`QURAN`, `SAHIH_HADITH`, `HASAN_HADITH`, or `SIYAR_TARIKH`) to every new source.
3. Include full vowelled Arabic (*Tashkil*) for Qur'anic verses, Hadith *Matn*, and Lexicon terms.
4. For any site or date with scholarly disagreement, populate `ikhtilaf_notes` with at least two attributed positions.
