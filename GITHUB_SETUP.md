# LocalSkills repository setup

Repository: https://github.com/mehey9184-maker/Localskills  
Default branch: `main`

## Clone on Windows

```powershell
cd "$HOME\Documents"
git clone https://github.com/mehey9184-maker/Localskills.git
cd Localskills
python LocalEats/scripts/validate_collection.py
```

Git will use your configured Git Credential Manager or existing GitHub authentication. Do not place this repository inside either LocalEats application repository; it is an independent skill collection.

## Pull the latest collection

```powershell
git pull --ff-only
python LocalEats/scripts/validate_collection.py
```

## Folder convention

- Each skill is an independent folder under `LocalEats/`.
- Each skill folder contains `SKILL.md` and `evals/evals.json`.
- Add one-level `references/`, `scripts/`, `README.md`, `SOURCES.md` or `QUALITY_REVIEW.md` only when useful.
- Keep collection-wide evaluation files in `LocalEats/evals/`.
- Keep cross-domain coordination in `localeats-intelligence`; keep domain-specific implementation detail in the relevant specialist skill.

## Before publishing a change

1. Read the target skill's current instructions and references.
2. Update its evaluation cases whenever a real failure mode is discovered.
3. Run `python LocalEats/scripts/validate_collection.py`.
4. Run the affected individual validator where present.
5. Inspect `git diff`, ensure no application secrets or private customer data are included, then commit and push.

A successful structural validator only verifies file/metadata/reference consistency. It does not prove that an AI agent follows the skill. Run the eval prompts in clean isolated sessions, preserve outputs, grade each assertion and compare against a no-skill baseline before claiming measured performance.
