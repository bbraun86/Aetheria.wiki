import os, re, shutil, sys, textwrap
from pathlib import Path

# ---------------------------------------------------------------------------
# usage: python organize_aetheria.py <source_dir> <output_dir>
# ---------------------------------------------------------------------------
src = Path(sys.argv[1])
dst = Path(sys.argv[2])
if dst.exists():
    shutil.rmtree(dst)
dst.mkdir(parents=True)

# helper to make dirs easily
def ensure_dir(p: Path):
    p.parent.mkdir(parents=True, exist_ok=True)

def clean_title(name):
    # CamelCase filename -> readable title
    return re.sub(r'([a-z])([A-Z])', r'\1 \2', name).replace('_', ' ').strip()

def write_page(path: Path, title: str, banner: str = None, body: str = ""):
    ensure_dir(path)
    with open(path, "w", encoding="utf-8") as f:
        if banner:
            f.write(f"![{banner}](images/{banner}.png)\n\n")
        f.write(f"# {title}\n\n{body.strip()}\n")

# ---------------------------------------------------------------------------
# Build folders
folders = ["Lore/Aetheria", "Lore/Continuum", "Characters",
           "Items/Wondrous", "Items/Weapons", "Systems",
           "Divisions/Incidents", "Meta"]
for f in folders:
    (dst / f).mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Copy every markdown as is to begin
for f in src.rglob("*.md"):
    rel = f.relative_to(src)
    out = dst / rel
    ensure_dir(out)
    shutil.copy(f, out)

# Example banner injection / header normalization
for f in dst.rglob("*.md"):
    text = f.read_text(encoding="utf-8")
    lines = text.splitlines()
    # guarantee a header
    if not any(l.startswith("#") for l in lines[:5]):
        title = clean_title(f.stem)
        lines.insert(0, f"# {title}")
    new = "\n".join(lines)
    f.write_text(new, encoding="utf-8")

# ---------------------------------------------------------------------------
# Create Home, Sidebar, Contribution Guide
home = textwrap.dedent("""\
    ![Aetheria Banner](images/AetheriaBanner.png)

    # 🜏 Aetheria Codex
    *An Archive of the Continuity Hub and its Worlds*

    Welcome to the **Aetheria Codex**, a living compendium documenting the planes,
    heroes, and technologies that keep the Flow of Continuity intact.

    ## Quick Links
    - [Lore Overview](Lore/Aetheria/AetheriaOverview)
    - [Continuity Doctrine](https://github.com/bbraun86/Aetheria/wiki/ContinuityDoctrine)
    - [Elemental Fusion Crafting Mastery](https://github.com/bbraun86/Aetheria/wiki/ElementalBinding)
    - [Codex of Artifacts](Items/Wondrous/AntigravityGloves)

    > *“Continuity is the soul’s gravity. Lose it, and we all fall.” — Bebren of Continuity*
""")
write_page(dst / "Home.md", "Aetheria Codex", body=home)

sidebar = textwrap.dedent("""\
    # 🜏 Aetheria Codex
    [Home](Home)

    ## 🌍 Lore
    - [Aetheria Overview](Lore/Aetheria/AetheriaOverview)
    - [Continuity Doctrine](Lore/Continuum/ContinuityDoctrine)

    ## ⚙️ Systems
    - [Elemental Fusion Crafting Mastery](https://github.com/bbraun86/Aetheria/wiki/ElementalBinding)

    ## 🧙 Characters
    - [Bebren](Characters/Bebren)
    - [Claire](Characters/Claire)
    - [Ka’en](Characters/Kaen)
    - [Chief Artificer Abner](https://github.com/bbraun86/Aetheria/wiki/CharactersChiefArtificerAbner)

    ## ⚔️ Items
    - [Antigravity Gloves](Items/Wondrous/AntigravityGloves)
    - [Cloak of Leaves](Items/Wondrous/CloakOfLeaves)
    - [Bracers of Thrown Weapons](Items/Wondrous/BracersOfThrownWeapons)
    - [Ampule Bolt](Items/Weapons/AmpuleBolt)

    ## 🧩 Divisions & Incidents
    - [Division 00](Divisions/Division00)
    - [Incident 04-β “The Whisper Choir”](Divisions/Incidents/WhisperChoir)

    ## 🧠 Meta
    - [Contribution Guide](Meta/ContributionGuide)
""")
write_page(dst / "_Sidebar.md", "_Sidebar", body=sidebar)

guide = textwrap.dedent("""\
    # Contribution Guide
    Welcome to the **Aetheria Codex** collaborative wiki!

    ## Folder Rules
    - **Lore/** → Worlds, histories, myths, geography.
    - **Characters/** → One page per individual.
    - **Items/** → Wondrous, weapons, armor, artifacts.
    - **Systems/** → Game mechanics and house rules.
    - **Meta/** → Administrative pages (Home, Sidebar, Guide).

    ## Naming
    Use CamelCase filenames (e.g. `CloakOfLeaves.md`) and make the first line a
    level-1 header (`# Cloak of Leaves`).

    ## Linking
    Example:
    ```
    [Claire](Characters/Claire)
    ```

    ## Adding Pages
    1. Place the new `.md` in the correct folder.
    2. Add a header and content.
    3. Add it to `_Sidebar.md`.

    > *“A record unlinked is a memory unanchored.” — Archivist Themn*
""")
write_page(dst / "Meta" / "ContributionGuide.md", "Contribution Guide", body=guide)

print(f"\n✅ Reorganized wiki written to: {dst}\n")
