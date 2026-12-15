# MakerWorld Publishing Guide

How this repo's models are published on MakerWorld. Sections 1–4 describe the live listing as of 2026-12-08 (v2.16, 27 print profiles); use them as the template for updating it.

Live listing: https://makerworld.com/en/models/3673397-coin-cell-sleeves-for-battery-daddy-aa-aaa-c-d (the slug follows the title; old links redirect)
Designer account: EChrisDenney
Released: 2026-11-23
Platform decision: MakerWorld only (not Printables), to avoid managing two platforms.

> Claude Code drives Chris's own Chrome through the Claude in Chrome tools (`mcp__claude-in-chrome__*`), where he is signed in to MakerWorld, and does the uploads itself; `file_upload` takes files straight from `build/makerworld/<CELL>/attach/`. The built-in browser pane can't upload files, and plain web fetches get MakerWorld's Cloudflare check.
>
> **Automation:** `python3 tools/makerworld_kit.py <CELL>` builds everything for one cell's upload in `build/makerworld/<CELL>/`: the Bambu Studio `.3mf`, the four STLs, the `.scad`, the profile pictures, the profile title and description, a description table row and tags, and a ready-to-paste prompt for Claude in Chrome. See section 5.

---

## 1. How MakerWorld structures a model (the "one project, many sub-projects" setup)

MakerWorld has two levels:

| Level | MakerWorld name | What it holds | Ours |
|---|---|---|---|
| Top | **Model** (a "design") | Title, cover, gallery, description, tags, categories, license, **raw model files** (SCAD + STLs) | One model: "Coin-Cell Sleeves for Battery Daddy (AA/AAA/C/D)" |
| Under it | **Print Profiles** (shown on the page as "Print Files") | One sliced Bambu Studio `.3mf` project each, with its own title, short description, pictures, filament use, print time | One profile per sleeve, i.e. per cell and slot (27 as of v2.16) |

So the "sub-projects" are **print profiles**. Each sleeve is a print profile inside the single model, rather than a separate model per cell. Downloaders pick a profile from the "Print Files" list on the right, or grab the raw STLs/SCAD.

**Adding a new cell size = add a new print profile to the existing model + add its STLs to the raw files + update the description table/tags.** Do not create a new model for it.

---

## 2. Model-level fields (the main upload form)

| Field | Value we used |
|---|---|
| Title | `Coin-Cell Sleeves for Battery Daddy (AA/AAA/C/D)` |
| Categories | **Organizers**, **Tools** |
| License | **Creative Commons Attribution-ShareAlike (CC BY-SA)** |
| Allow remixes / re-creation | Yes |
| Allow others to upload print profiles to this model | **No** |
| NSFW | No |
| AI-generated content (AIGC) | No |
| Paid / exclusive | No (free, not exclusive) |
| Submit as private | No (public) |
| Source | Original design (not a remix) |
| Contest | None |

### Tags (40)
`battery daddy`, `battery organizer`, `battery storage`, `coin cell`, `button cell`, `multicolor`, `key fob`, then every cell code and common alternate name: `lr41`, `ag3`, `sr41`, `lr44`, `ag13`, `sr44`, `lr621`, `ag1`, `sr621`, `lr754`, `lr1130`, `ag10`, `lr54`, `sr626`, `ag4`, `sr721`, `ag11`, `sr58`, `sr920`, `ag6`, `lr921`, `sr927`, `ag7`, `sr57`, `cr1220`, `cr1616`, `cr1620`, `cr1632`, `cr2016`, `cr2025`, `cr2032`, `cr2430`, `cr2450`

When adding a cell, add its code and its letter-style alternate names as tags (e.g. `lr44` and `ag13`; not the bare numbers like `357`). MakerWorld allows 50.

### Gallery (model page)
Real-life photos are flagged as "real-life photo" on upload; renders are not. The real-life flag exists **only in the model gallery**: the print-profile form has no such option, so profile pictures are always ordinary pictures. Each cell's own photos live on its print profile; don't copy them into the gallery.

The gallery is a small curated set, not a photo of every sleeve (that's what the profiles are for). Popular models like this one (the Gridfinity PowerCell Organizer: 87 profiles, 14 gallery images; Battery Daddy Adapters: 20 profiles, 7 images) show the range and the idea: a hero shot of the whole case, a few close-ups, one cartridge out. Still to do: replace the launch gallery (the first six sleeves only, plus renders of the AA sleeves) with a hero photo of the case holding every sleeve as the cover.

### Raw model files (109 files)
Uploaded flat (no folders):

- `battery_daddy_coin_sleeve.scad` — the parametric source (v2.16; since v2.14 Customizer dropdowns for cell, slot and part; internals hidden). MakerWorld recognized it as OpenSCAD, which enabled the **Customize** button (MakerWorld's Parametric Model Maker), used 76 times by 2026-12-07. Keep this file's Customizer parameters clean, since they're what the public sees in that tool.
- Four STLs per sleeve (27 sleeves, 108 STLs), named `<KEY>_<part>.stl`, where `<KEY>` is the build key (`CR2032`, `CR2032_C`, `LR621_AAA`):
  - `<KEY>_tube.stl`
  - `<KEY>_core.stl` (the cartridge)
  - `<KEY>_cap_body.stl`
  - `<KEY>_cap_text.stl` (the second-color label)
- Add raw files **one per edit** (see the 2026-12-06 gotchas in section 6).

---

## 3. Description (model page)

Built with the rich-text editor: paragraphs, `h3` headings, bullet lists, bold, one table, one link. Structure:

1. **Opening line:** "Let me know if there's a battery size you need. I'll add it ASAP!"
2. **Pitch paragraph:** button cells end up loose in a drawer; each sleeve drops into an AA, AAA, C or D slot and holds a stack of cells "like a sleeve of cookies". Lists every cell, in table order.
3. **How it works** (h3): bullets for **tube** (fits the slot), **cartridge** (one pocket per cell, shelves so cells never touch), **cap** (snap-on, cell name in a second color, readable through the clear lid). Then: "To grab a cell: pull the sleeve out, tip out one cell, and put it all back."
4. **Table:** Cell | Also sold as | Slot: cells per sleeve | Common uses, one row per cell in `CELLS` order (button cells, then coin cells, by code), the same table as the README's. Put it in as the kit's HTML (`cell_table_html`), whose `<colgroup>` keeps the Cell column from wrapping. Under it, this fixed sentence: "Every sleeve has been printed and fit-tested in a real Battery Daddy case, and each one has its own print profile. Car keys vary by model and year, so check the code on the old cell first."
5. **Printing tips** (h3): 100% scale (fit is tuned on real prints); 0.4 mm nozzle, PLA fine; orientation (tube upright, cartridge on its flat back with a brim, cap face-down); single-color printers pause at the label layer or print the cap in one color. (No wall-thickness note: since 2026-12-07 the description doesn't mention it.)
6. **Fit notes** (h3): slots vary a little and narrow toward the bottom; tube OD is 14.23 mm (AA), 10.73 mm (AAA), 25.2 mm (C) and 32.97 mm (D), tuned on a Bambu X1C; if tight/loose, see the GitHub repo for how the fit was tuned.
7. **Customize it** (h3): everything comes from one parametric OpenSCAD file, included in the raw files with plain STLs; link to `github.com/EChrisDenney/accessories-for-battery-daddy`.
8. **Trademark disclaimer** (italic): "Battery Daddy is a trademark of Ontel Products Corporation. This is an independent project, not affiliated with, sponsored by or endorsed by Ontel."

When adding a cell: update the cell list in the pitch and replace the table with the kit's HTML. The sentence under the table stays as it is.

---

## 4. Print profiles (one per sleeve)

All 21 follow the same pattern, so new ones should too.

### Profile title format
`<CELL> sleeve v<version> - 0.2mm, PLA, 2 colors`
e.g. `CR2032 sleeve v2.8 - 0.2mm, PLA, 2 colors`; a sleeve in another slot adds the slot: `CR2032 C sleeve v2.12 - ...`. The version is the one the profile's `.3mf` was built from (v2.8 to v2.13 on the live profiles); a sleeve whose geometry hasn't changed keeps its profile and version.

### Profile description template
```
<CELL> / <ALT> / <ALT> sleeve: holds <N> cells in a(n) <AA|AAA|C|D> slot.
- Bambu X1C, 0.4 mm nozzle, 0.20 mm Standard, Bambu PLA Matte.
- Filament 1 (white): tube, cartridge and cap body. Filament 2 (blue): cap label.
- Tube prints upright; cartridge lies on its flat back with a brim; cap prints face-down.
- Print at 100% scale; the fit is tuned on real prints.
```
Alternate names are separated by slashes, e.g. `LR44 / AG13 / 357 / A76` (since 2026-12-07; CR cells have none).

### Slicer setup baked into each .3mf
- Printer: Bambu X1 Carbon, 0.4 mm nozzle, 0.20 mm Standard process
- **One plate** with all three parts (tube, cartridge, cap)
- **Two filaments (needs AMS):** Filament 1 white `#FFFFFF` (tube, cartridge, cap body); Filament 2 blue `#46A8F9` (cap label)
- Profile pictures: exactly two per profile, `images/<CELL>/<CELL>_in_case.jpg` then `<CELL>_cartridge.jpg` (since 2026-12-07; no plate render or group shot). **The in-case photo must be the cover** (the key image in the model page's Print Files list): MakerWorld makes the plate render the cover by default and keeps it when photos are added later, so hover the photo and click "Set as cover" (it then reads "As cover"). Check: on the model page, `__NEXT_DATA__.props.pageProps.design.instances[].cover` should end in `.jpg`, not `.png`. Profile edit page: `makerworld.com/en/my/profiles/<profileId>/edit`.
- The `.3mf` must be written by Bambu Studio; `tools/bambu_export.py` does this from the command line (MakerWorld accepted it, 2026-11-28)
- "Raw STL zip" is available on each profile

### Current profiles (the `CELLS` order; the live page should follow it)

The order is set in ⋮ → Edit → **Change Order**, a drag-and-drop list (react-beautiful-dnd). Claude couldn't drive it on 2026-12-07 (keyboard lifts, simulated and real mouse drags all left the order unchanged), so Chris drags it by hand; a new profile lands at the bottom.

| Profile | Slot | Cells | Print time | Filament |
|---|---|---|---|---|
| LR41 sleeve v2.11 | AA | 8 | ~30 min | 7 g + 1 g |
| LR44 sleeve v2.8 | AA | 6 | ~35 min | 6 g + 1 g |
| LR621 sleeve v2.8 | AA | 11 | ~37 min | 8 g + 1 g |
| LR621 AAA sleeve v2.12 | AAA | 10 | ~23 min | 5 g + 1 g |
| LR754 sleeve v2.8 | AA | 6 | ~37 min | 8 g + 1 g |
| LR1130 sleeve v2.13 | AA | 9 | ~29 min | 6 g + 1 g |
| SR626 sleeve v2.11 | AA | 10 | ~30 min | 7 g + 1 g |
| SR626 AAA sleeve v2.12 | AAA | 9 | ~23 min | 5 g + 1 g |
| SR721 sleeve v2.16 | AA | 11 | ~31 min | 8 g + 1 g |
| SR920 sleeve v2.13 | AA | 11 | ~31 min | 8 g + 1 g |
| SR927 sleeve v2.16 | AA | 10 | ~30 min | 7 g + 1 g |
| CR1220 sleeve v2.16 | D | 15 | ~56 min | 28 g + 1 g |
| CR1220 C sleeve v2.16 | C | 12 | ~40 min | 16 g + 1 g |
| CR1616 sleeve v2.16 | D | 17 | ~1 h 0 min | 29 g + 1 g |
| CR1616 C sleeve v2.16 | C | 13 | ~43 min | 17 g + 1 g |
| CR1620 sleeve v2.8 | D | 15 | ~1 h 5 min | 28 g + 1 g |
| CR1620 C sleeve v2.12 | C | 12 | ~43 min | 16 g + 1 g |
| CR1632 sleeve v2.13 | D | 11 | ~56 min | 27 g + 1 g |
| CR1632 C sleeve v2.13 | C | 9 | ~41 min | 16 g + 1 g |
| CR2016 sleeve v2.10 | D | 17 | ~1 h 2 min | 30 g + 1 g |
| CR2016 C sleeve v2.12 | C | 13 | ~44 min | 17 g + 1 g |
| CR2025 sleeve v2.8 | D | 13 | ~1 h 6 min | 28 g + 1 g |
| CR2025 C sleeve v2.12 | C | 10 | ~42 min | 16 g + 1 g |
| CR2032 sleeve v2.8 | D | 11 | ~1 h 4 min | 28 g white + 1 g blue |
| CR2032 C sleeve v2.12 | C | 9 | ~42 min | 16 g + 1 g |
| CR2430 sleeve v2.13 | D | 11 | ~1 h 0 min | 28 g + 1 g |
| CR2450 sleeve v2.9 | D | 8 | ~57 min | 26 g + 1 g |
| CR2477 sleeve v2.17 (not printed yet) | D | 5 | ~54 min | 25 g + 1 g |

---

## 5. Checklist: adding a new cell size

Chris only has to name the cell, print it and send the photos. Claude does the rest, including publishing (since 2026-12-04 without waiting for Chris's OK; Claude flags anything for him to review afterwards).

1. **Model:** add the cell to `presets` in the `.scad` (max diameter × max thickness from a datasheet, slot, label) and to `CELLS` in `tools/build_all.py`; add its alternate names to `ALT_NAMES` and what it's used in (car keys first) to `USES` in `tools/makerworld_kit.py`. Bump the version, add change-log lines, update the `docs/coin-cell-sleeves.md` table. The README cell table is written by `makerworld_kit.py` (step 5).
2. **Build:** push a branch and run the GitHub Actions build (OpenSCAD isn't installed locally), then download the `sleeves` artifact into `build/ci-v<X.Y>/`.
3. **Bambu Studio project:** `python3 tools/bambu_export.py --dir build/ci-v<X.Y>/3mf <CELL>`.
4. **Print and photos:** Chris prints each new sleeve before publishing (since 2026-12-02); `tools/print_batch.py --no-tubes` puts every unprinted sleeve's cartridge and cap on one Bambu Studio plate (Chris reuses tubes he already has for the photos, since 2026-12-07). Nothing is published without his photos (since 2026-12-06): until they arrive the kit skips the cell and the README table leaves it out. **Exception:** if Chris asks to publish a sleeve before he can print it, add its key to `UNPRINTED` in `tools/makerworld_kit.py`; the kit then uses the plate render (as cover) and the generic photos in `images/generic/`, and the profile and the model page say it isn't printed yet. When its photos arrive, remove the key, rerun the kit, and update the live profile (photos, cover, description) and the sentence under the model-page table. When Chris sends photos, they go in `images/<CELL>/` as `<CELL>_in_case.jpg` and `<CELL>_cartridge.jpg` and the kit is rerun.
   - **Photo intake:** Chris drops his iPhone photos unnamed in `images/` (`IMG_1458.jpeg`, sometimes `.HEIC`). Tell them apart by the label printed on the cap (cell name and slot); each sleeve has one in-case shot (cap in its slot) and one cartridge shot (cartridge out of its tube, loaded). If a cap can't be read, ask Chris rather than guess.
   - Move each original to `~/Pictures/Battery Daddy photos (originals)/<KEY>/` as `<KEY>_in_case_IMG_nnnn.jpeg` / `<KEY>_cartridge_IMG_nnnn.jpeg`, so nothing unnamed is left in `images/`.
   - Resize into the repo with `sips -s format jpeg -Z 2000 <original> --out images/<KEY>/<KEY>_in_case.jpg` (about 0.6 MB). Keep the EXIF orientation tag as sips leaves it: browsers and MakerWorld honour it, and rotating the pixels as well turns the photo twice. Look at each result before committing.
5. **Upload kit:** `python3 tools/makerworld_kit.py --dir build/ci-v<X.Y>/3mf <CELL>` updates the README cell table and writes `build/makerworld/<CELL>/`: `attach/` (every file to upload, in one flat folder), `listing.md` and `claude_in_chrome_prompt.md`. Claude uploads straight from `attach/` (step 6).
6. **MakerWorld (Claude, in Chris's Chrome):** follow the kit's `claude_in_chrome_prompt.md` (it is also the checklist). Model page ⋮ → Edit → model Edit: add the STLs **one file per edit** (several at once can silently fail to publish; see the 2026-12-06 gotchas in section 6), and replace the `.scad` only if its version changed, set the title, and change the description with the CKEditor instance (`.ck-editor__editable`'s `ckeditorInstance.getData()` / `setData()`), which is far more reliable than clicking through the table. In a second tab, ⋮ → Add Print Profile: upload the `_bs.3mf`, name, description, pictures. Give it a once-over yourself (title, description, table, pictures, the right `_bs.3mf`); if it looks reasonable, tick the guidelines box and publish both (profile first), then tell Chris anything you'd like him to review. (Until 2026-12-04 this step waited for his OK.) Both go through MakerWorld's "Verifying" review. (Chris can still paste the prompt into Claude in Chrome himself and drag in `attach/`.) The prompt edits the existing model: raw files (four STLs and the updated `.scad`), a new print profile from the `.3mf` with the kit's title, description and pictures, the whole description table (one row per cell, with each slot's cells per sleeve and ✅ if printed) and the fixed sentence under it, and the tags.
   - **Tools:** the `mcp__claude-in-chrome__*` tools in Chris's own Chrome, where he is signed in to MakerWorld; nothing to set up. Load them in one ToolSearch call (`tabs_context_mcp`, `tabs_create_mcp`, `tabs_close_mcp`, `navigate`, `computer`, `find`, `read_page`, `get_page_text`, `javascript_tool`, `file_upload`), work in new tabs, and close them at the end. The app's built-in browser can't fill file inputs, so it can't do this.
   - `file_upload` takes local paths from `attach/`, up to 10 MB per call: upload the files a few at a time.
   - `javascript_tool` refuses to return page HTML ("BLOCKED: Cookie/query string data"); return booleans, counts or short text instead.
   - Refs go stale when the page re-renders (after a checkbox or upload): `find` the button again rather than reusing an old ref, and take a screenshot between menu clicks so the menu has opened.
   - After Publish, MakerWorld asks **"Did you change the model geometry of any object?"** (default "Yes, users must be notified", which sends a notice to everyone who uploaded print profiles). Answer **No** when a release only adds a cell. Answer Yes only if an existing sleeve's geometry changed, and ask Chris for the notice text. (CR1632, CR1632 C, CR2430, LR1130 and SR920, 2026-12-06: No. CR2450, 2026-11-28: No. CR2016, 2026-11-29: No. LR41 and SR626, 2026-12-01: No. LR621 AAA, 2026-12-03, and CR2032 C, 2026-12-03: No. SR626 AAA, CR1620 C, CR2016 C and CR2025 C, 2026-12-04: No.)
7. After it's published, Claude adds the key (e.g. `CR2032_C`) to `ON_MAKERWORLD` in `tools/makerworld_kit.py`, so later kits keep its row in the model-page table. Kits list only published sleeves plus the ones in the current run, in run order, so run several kits' prompts in the order they were built.
8. If the requester asked in the comments, Chris replies there (the kit drafts a reply).
9. If the SCAD version changed, consider re-uploading the other profiles with the new version in their titles: run the kit with no cell names to build kits for every cell.

## 6. Community feedback, requests and publishing log

- 4 reviews/comments; one 5.0 rating on the CR2032 profile ("Works great!").
- @louis.arseneau remixed it with a small arrow showing which end opens, because cells spilled out when opening. (Possible design improvement: an orientation marker on the cap or tube; in the CLAUDE.md backlog.)
- @user_1197352829 asked whether a **CR2450** would fit. It does: v2.9 adds a CR2450 sleeve (D slot, 8 cells, not printed yet, so it uses the generic photos). Its print profile was published on 2026-11-28 with Claude in Chrome, using the upload kit; the reply to the comment is Chris's to post.
- **CR2016** (v2.10, D slot, 17 cells, generic photos) was added as a popular size; its print profile was published on 2026-11-29 with Claude in Chrome, using the upload kit.
- **LR621 AAA** and **CR2032 C** (v2.12, printed by Chris, his photos) were published on 2026-12-03: LR621 AAA by Claude in Chrome, CR2032 C by Claude Code driving Chrome directly. That edit also changed the table to one row per cell and the title to "(AA/AAA/C/D)".
- **SR626 AAA**, **CR1620 C**, **CR2016 C** and **CR2025 C** (v2.12, printed by Chris, his photos) were published on 2026-12-04 by Claude Code driving Chrome, making 16 print profiles. The same day the CR2450, CR2016, LR41 and SR626 profiles got Chris's real photos in place of the generic ones, and lost their "Not printed by me yet" bullet; every sleeve is now ✅. Their covers stayed the plate renders until 2026-12-06, when Claude set each in-case photo as cover (all 16 profiles now have a photo key image).
- **CR1632** (D and C), **CR2430**, **LR1130 / AG10** and **SR920 / 371** (v2.13, printed by Chris, his photos) were published on 2026-12-06 by Claude Code driving Chrome, making 21 print profiles; all five passed review within minutes, each with its in-case photo as cover (set automatically when the photos are uploaded with the profile). The same day the model description got the Common uses table (car keys) and lost the ✅ marks, and 9 tags were added (cr1632, cr2430, lr1130, ag10, lr54, sr920, ag6, lr921, key fob; 29 of MakerWorld's 50).
- **SR721 / 362**, **SR927 / 395**, **CR1220** (D and C) and **CR1616** (D and C) (v2.16, printed by Chris, his photos) were published on 2026-12-08 by Claude Code driving Chrome, making 27 print profiles, each with its in-case photo as cover. The same edit put the 24 STLs and the v2.16 `.scad` in the raw files (109) and added 8 tags (sr721, ag11, sr58, sr927, ag7, sr57, cr1220, cr1616; 40 of 50). The LR41, LR44, LR621 and LR621 AAA profile descriptions got their SR names.
  - **Upload gotchas from this run:** a raw file needs time to finish uploading before Publish, or the edit saves without it (no error): about 10 s for a file under 1 MB, 20 s for 1–2 MB, 30–40 s for a 6–10 MB core. Reload the Edit page after each edit and check the file names. `file_upload` calls in one `browser_batch` share the 10.4 MB limit, and a batch with more than about 3 minutes of waits times out, so batch by size. On the new-profile form, click the name field by its position (a `ref` click can miss it, and the typing then goes nowhere); check the value afterwards.
- **CR2477** (v2.17, D slot, 5 cells) was requested by a MakerWorld user and published on 2026-12-15 by Claude Code driving Chrome, before it was printed: Chris was away until 2026-12-23 and asked for the generic photos. Its cover is the plate render, and the profile and the sentence under the model-page table say it isn't printed yet. Raw files: 113; tags: 41 of 50. **To do once Chris sends photos:** swap them in, set the in-case photo as cover, drop the "Not printed by me yet" bullet, restore the normal sentence under the table, and empty `UNPRINTED`.
  - **Gotcha:** MakerWorld's form says at least one photo of the printed model is required or the profile may be taken down. "Set as cover" moves that picture to first place; a click by `ref` or position missed the button, and a `javascript_tool` `.click()` on it worked.
- **SR41, SR44 and SR621** (silver-oxide names for the LR41, LR44 and LR621 sizes, so the existing sleeves hold them) were added to the description table's Also sold as column and as tags on 2026-12-07 (32 tags). No new sleeves or files.
  - **Gotchas from this run:** the profile form refills the name from the 3mf a few seconds after upload, so set the name after the photos. On the model Edit page, adding all 21 new raw files in one edit greyed out Publish and sent nothing (twice, no error). What works: **one raw file per edit** (`file_upload` with one path, wait about 8 s, Publish, answer No, Confirm), repeated; a 4-file edit once saved without its files. Each edit becomes a pending draft that the Edit page shows at once, so there's no need to wait for review between edits. To replace the `.scad`, add the new one in an edit (the row shows "Duplicate file names exist"), delete the old 12 KB row in the same edit, then Publish; check the size on reload. `file_upload` inside one `browser_batch` counts all its files against the one 10 MB limit.
  - **Description table widths:** MakerWorld's CSS lets table cells break anywhere, so the Cell column shrank until names split ("LR62/1"). Its CKEditor keeps a `<colgroup>`, so the table now has column widths 14 / 22 / 17 / 47 % (Cell / Also sold as / Slot / Common uses): names stay on one line and the uses wrap. `makerworld_kit.py` writes the table as HTML with these widths (`cell_table_html`, `COL_WIDTHS`); put that in with `getData()` / `setData()`, not the markdown.
- **LR41** and **SR626 / 377** (v2.11, AA slot, 8 and 10 cells, generic photos) were requested. Both profiles were published on 2026-12-01. The SR626 upload also switched the live description table to the Printed column and the fixed note under it.
- Stats: 9 likes, 48 collections, 21 downloads, 23 customizations on 2026-11-28; 20 likes, 131 collections, 60 downloads, 38 prints, 76 customizations on 2026-12-07. Every comment thread had a reply from Chris on 2026-12-07.
