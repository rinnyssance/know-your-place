# Know Your Place source asset archives

This archive branch preserves the exact nine approved ZIP packs created under Erin Joel Moore's (Rinnyssance) creative direction, with AI-assisted artwork, code, documentation and original music. The audio pack's individual Freesound CC0 credits are inside that ZIP and the development branch README. Project-owned content retains the existing project rights; public access does not grant an open-source or CC0 license.

Five packs are stored as complete ZIPs. Four exceed the connection's single-upload limit and are stored as consecutive byte parts; these are NOT modified or recompressed archives. The index contains byte counts, SHA-256 and Git blob IDs for every part and each original. To reconstruct all nine exact originals, clone this branch and run:

```sh
git clone --single-branch --branch assets/source-packs-2026-12 https://github.com/rinnyssance/know-your-place.git know-your-place-archives
cd know-your-place-archives
python asset-packs/restore_packs.py
```

The fully verified ZIPs appear in `asset-packs/restored/`. To restore one, pass `--name FILENAME.zip`; to choose output directory, pass `--out PATH`. Keep the index alongside the parts. No credentials, private continuation files, or personal information are needed.

Use the runtime assets, documentation and Codex plan on the branch `codex/world-assets-and-roadmap` for day-to-day development rather than merging this archive branch into main.
