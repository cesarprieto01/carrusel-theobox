# TheoBox · Today section (Carousel to TheoBox)

Interactive prototype of the **TheoBox** promotional section for the Theo app's **Today** screen: it introduces the TheoBox speaker and its 9 Theolings, and sends parents to the TheoBox website to buy.

- **Live prototype:** https://theo-home-theobox.vercel.app
- **Developer mode (inspect + download assets):** https://theo-home-theobox.vercel.app/theobox.html?dev
- Options: **A** `theobox.html` (current design) · **B** `theobox-b.html` (approved update). Hidden from the switch but still online: **D** `theobox-d.html` · **E** `theobox-e.html` · **F** `theobox-f.html`. Add `-oscuro` for dark (e.g. `theobox-b-oscuro.html`).

> This is a **design prototype in HTML**, not production code. Use it as the visual and behavioural spec; build it natively with Theo's design system.

---

## Developer mode

Open the prototype on a computer. The panel on the right is the handoff tool:

| Action | How |
| --- | --- |
| Inspect a layer | Click **`</>`** in the panel (or press **⇧D**), then click anything in the TheoBox section |
| See distances | With a layer selected, hover another one — distances appear in red |
| Clear selection | `Esc` |
| Tap the app while inspecting | **Use app** |
| Light / dark | Sun / moon buttons in the panel header |
| Share a link that opens in dev mode | Link button (copies `…/theobox.html?dev`) |

For each layer the panel shows **size and position (pt)**, padding, gap, corner radius, **typography** (font, size, weight, line height, letter spacing, color), colors in hex, borders, shadows, **the analytics event** of that card, and — for images — a **thumbnail with @2x/@3x downloads**. **Copy CSS** copies the main properties.

**Download section (.zip)** gives you every asset at @2x and @3x plus `specs.json` (measures of every layer) and a short README.

Units: **1 pt = 1 CSS px** on the 390 × 844 pt phone.

---

## Options in exploration (bigger Theolings + context)

Asked by Francisco on 2026-11-30: the figures are the most eye-catching part and look too small. The goal is still to sell the speaker; families love the Theolings and buy them as extras, so they also read as a gallery. Switch between options with the **A · B** control at the top-left (keeps theme and scroll). B is the approved update (2026-12-02). D, E and F are hidden from it and only open by direct link; on their own page the switch shows them as the current option.

| Option | Page | Idea |
| --- | --- | --- |
| A · Current design | `theobox.html` | Current design (unchanged) |
| B · Approved update | `theobox-b.html` | **Approved (2026-12-02).** Formerly C · Theolings first. D after Rodrigo's feedback (2026-12-01). No *How it works* card, so the speaker is not shown twice: the header explains the product (✦ NEW PRODUCT ✦, Meet TheoBox, "Place a figure on top to hear a Bible story, song, or prayer.", the speaker with a Theoling on its ring) and the row starts with Jesus, the same Theoling that is on the speaker. As the row scrolls, the speaker shows the first visible Theoling (with its music notes). Title **Meet TheoBox** (Rodrigo suggested "Meet TheoBox device"; "device" removed on 2026-12-02) and the eyebrow reads **✦ New product ✦** so it reads as a physical product, not more app content. **Final copy approved 2026-12-02:** NEW PRODUCT · Meet TheoBox · "Place a figure on top to hear a Bible story, song, or prayer." · **Shop TheoBox →** (replaces "New · Physical device", "Place one of 9 Theolings…" and the yellow "Shop now"). Typography cleaned up (2026-12-01): small caps eyebrow **✦ NEW PRODUCT ✦** (stars at both ends, as in A) (11.5 pt bold, +8 % tracking), title 28/30 pt with −0.6 tracking, body 14/20, names 14/18. Every card follows one pattern: image → name → **Shop now** capsule (App Store style: white capsule with teal text in medium weight and the bag icon from the yellow button, 28 pt, no arrow; dark theme uses a navy capsule). The last card is the product itself: "Bring TheoBox home" / "The Bible story speaker" with a navy **Shop now** capsule inside the card and a bigger speaker on the right; the card is 278 × 182 pt so its bottom lines up with the other cards' Shop now buttons (no label underneath). Each capsule is part of its card, so a tap counts as that card's `eng_theobox_carousel_<card_id>_click`. The yellow button from A stays in the header, now reading **Shop TheoBox** (bag icon, straight arrow, the speaker's bottom lines up with it as in A) and fires `eng_theobox_section_shop_now_click` (kept on 2026-12-02). `card_position` now goes from 1 (Jesus) to 10 (`complete_box`) because `lifestyle` is gone; **confirm with Product**. Every Theoling is the same height (130 pt of figure, measured on its solid pixels so shadows and halos don't count) with all heads on one line, Baby Jesus included; they sit inside their card and only come out 14 pt at the top, so there is no empty band above the row. Cards are 134 × 124 pt. Header is 176 pt and the section 416 pt (+76 vs A); its content starts 24 pt higher than in A, the wave background stays put. |
| D · Big Theolings *(hidden)* | `theobox-d.html` | Option A's header as is (what it is + Shop now, speaker with the Theoling on its ring). Row: **How it works** card without the cropped photo or a second speaker: Theodore (the mascot) comes out of the top like the other figures and, when the card comes into view, his music notes appear ("Place a Theoling on TheoBox and hear its Bible story.", Learn more) → the 9 Theolings at the same size (196 pt, ~2.4× A; St. Michael compensated for his wings) coming out of their cards → **Bring TheoBox home** card ("The Bible story speaker", the speaker with Jesus on its ring, Choose yours; everything stays inside the card). The Theoling on the speaker is the first one in the row; it hops when the row stops and the speaker shows that character's own visual music notes (no sound). Section is 400 pt (+60). Same `card_id`s and positions as A. |
| E · Collection *(hidden)* | `theobox-e.html` | Redesign of the McFly Product Lab draft: A's header, then 11 tall product cards (148 × 288 pt; first and last 236 pt). **How it works** (real photo, "Place a figure. The story begins.", "Screen-free Bible stories, prayers and songs.", *See how it works*) → each Theoling with its name, one line about who it is in its story and a soft *See figure* button → **Bring TheoBox home** (speaker with Jesus on the ring, Theodore and Noah, "Start your family's collection.", the only dark primary button *Choose your TheoBox*). Same `card_id`s and positions as A. Section is 400 pt. |
| F · Speaker first *(hidden)* | `theobox-f.html` | D without A's header block. ✦ New ✦ **Meet TheoBox** stays fixed above the row (it does not scroll). Once the speaker card leaves the row, a small outlined *Shop TheoBox ↗* button fades in next to the title (`eng_theobox_section_shop_now_click` with `cta_id: shop_sticky`), so there is always a way to buy without two Shop buttons on screen at once. The first and last cards share one pattern: the TheoBox speaker on the left with a Theoling on its ring, coming out of the top of the card to the same height as the other Theolings' heads, and the text on the right. First card: Theodore on the speaker, "Place a Theoling on top and its Bible story begins." and **Shop now** (same `eng_theobox_section_shop_now_click`), with a *Learn more ↗* label below like the other cards. Tapping the card or *Learn more* counts as the `lifestyle` card (position 1, as *How it works* in A: click and view events); when it comes into view Theodore drops onto the ring and the ring lights up. Both speakers send up a soft stream of music notes while their card is on screen (teal for Theodore, gold for Jesus; no sound, off with Reduce Motion). The figures stand on the speaker's centre button. Last card: Jesus on the speaker, "Bring TheoBox home", "The Bible story speaker", *Choose yours*. Same `card_id`s and positions as A (1–11). Section is 305 pt (−35 vs A). |

Options were renamed on 2026-12-01: the old B (Big Theolings) is now D, the old C (Speaker first) is B, the old D (Collection) is E, and the old E (Theolings first) is C. The first links shared keep working: `theobox-c1.html` → D, `theobox-c1b.html` → B, `theobox-d1.html` → E (redirects in `vercel.json`). In the code the options are still `a` / `c1b` / `e` / `c1` / `d1` (`tools/build.py`: `PUBLICO` maps them to the public letters, `OCULTAS` hides D, E and F from the switch).

Renamed again on 2026-12-02, once C was approved: C (Theolings first) is now **B · Approved update** and the old B (Speaker first) is hidden as **F**. The letter C is not reused, so `theobox-c.html` redirects to B; `theobox-c1b.html` now goes to F. An old `theobox-b.html` link now opens the approved update. `creative_version` follows the letter: `v1` (A), `b` (approved), `d`, `e`, `f`.

Motion follows Apple's fluid-interface rules (springs, interruptible, *Reduce Motion* removes it). Analytics are the same events and `card_id`s as A, with `creative_version` = `v1` (A) / `b` / `c` / `d` / `e` (C has no `lifestyle` card, so its positions shift by one). Copy (Theoling one-liners, "The Bible story speaker", "Bible stories, prayers & songs") is a draft for Content to review. Built by `tools/opcion_c.py` (shared pieces in `tools/opcion_b.py`; earlier explorations B2, B3, C2–C4 are still in that code but no longer published).

## What the section does

Placed **right after Daily Missions** on Today (the Advent card and everything below moved down; nothing else in the home changed).

1. **Header** – “✦ New ✦” label, **Meet TheoBox**, “Place one of 9 Theolings on top and its Bible story begins.” and a **Shop now ↗** button. On the right, the TheoBox speaker with a Theoling standing on its center ring and a soft yellow glow.
2. **Carousel** (horizontal, native scroll-snap, ~3 cards visible):
   1. **How it works** (double width) – child placing a figure on the speaker, label **Learn more ↗**
   2. – 10. one square card per Theoling: Jesus, Theodore, David, Noah, Good Shepherd, Mary, Joseph, Baby Jesus, St. Michael
   11. **Bring TheoBox home** (double width) – speaker + figures, **Choose yours ↗**, label **Shop TheoBox ↗**
3. **Interaction** – when the row is scrolled, the first visible Theoling jumps onto the speaker in the header and the ring lights up. On first appearance the cards enter with a short stagger (disabled with *Reduce Motion*).
4. **Tap anything (any card or Shop now) → the phone's default browser opens (Safari / Chrome), outside the app**, always on the same page: **https://box.theopray.com/**. No in-app browser / SFSafariViewController / Custom Tabs.
   - Before leaving, a short notice slides up above the tab bar: **“Opening in your browser · box.theopray.com”** (≈0.9 s, then the browser opens). Light theme: navy notice; dark theme: cream notice.
   - The ↗ arrow on *Shop now*, *Choose yours*, *Learn more* and *Shop TheoBox* tells people beforehand that it leaves the app.
   - Accessibility: every card and the button say “… Opens in your browser”.
   - Native: iOS `UIApplication.shared.open(url)`, Android `Intent(ACTION_VIEW, uri)` (React Native: `Linking.openURL`).
5. Soft wave background behind the section (two gentle curves, vertical fade into the page).

### Analytics (per Product ticket, 2026-11-10)

| Event | When |
| --- | --- |
| `eng_theobox_carousel_<card_id>_click` | Once per deliberate tap on a card, **before** opening the browser. Scrolling never counts. |
| `eng_theobox_carousel_card_view` | Card ≥ 50 % visible for 1 continuous second, foreground, once per card per screen visit |
| `eng_theobox_section_shop_now_click` | *Shop now* button — **not in the ticket, confirm with Product** |

Properties (`destination_id` is `theobox_web` for every card, since they all open the same page): `placement`, `carousel_id=theobox_shop`, `card_id`, `card_position`, `creative_id`, `creative_version`, `destination_id`, `app_language`.
`card_id` values: `lifestyle`, `jesus`, `theodore`, `david`, `noah`, `good_shepherd`, `mary`, `joseph`, `baby_jesus`, `archangel_michael`, `complete_box`.
In the prototype the events are printed to the browser console.

### Design tokens used

- Fonts: **Neue Montreal** (titles, labels, buttons) and **Mulish** (body).
- Title `#00516D`, text `#2F5B6B`, accent teal `#1E8DA5`, honey button `#F5DB78` / `#06325A`, card `#FFFFFF` with curve `#BBD6EB`-family blue; dark theme equivalents in `theobox-oscuro.html`.

---

## Repository

```
theobox.html / theobox-oscuro.html   option A, the Today screen with the section (light / dark) — generated
theobox-b|d|e|f[-oscuro].html        options B (approved), D, E and F — generated
theobox-dev.js / theobox-dev.css     developer mode (inspector, distances, downloads, panel)
assets/theobox/                      images used by the section (WebP)
assets/theobox/dev/                  handoff assets: transparent PNGs @2x/@3x
source/home-light.html, home-dark.html   the current Theo home this is inserted into
tools/build.py                       rebuilds every page from source/ (python3 tools/build.py)
tools/opcion_c.py, opcion_b.py       options B, D, E and F (opcion_b holds shared pieces)
tools/revisa-detalles.js             flags clipped text and figures that leave their card
expo-viewer/                         Expo Go app that opens the live prototype full screen
vercel.json                          "/" → theobox.html, old option links → new ones
```

### Run locally

```bash
python3 tools/build.py          # only if you changed tools/build.py
python3 -m http.server 5208     # then open http://localhost:5208/theobox.html
```

**Detail check:** `tools/revisa-detalles.js` lists clipped or hidden text and figures that are cut off or leave their card (it measures the visible pixels, not the image box). Paste it in the browser console on any page, or `eval` it after scrolling the row.

### Try it on an iPhone (Expo Go)

```bash
cd expo-viewer && npm install && npx expo start --lan
```
Scan the QR with the iPhone camera (same Wi-Fi). It loads the live Vercel prototype; taps open the TheoBox page in Safari, as in production.

### Fonts

**Neue Montreal is a licensed font and is not included in this public repo.** Locally the page falls back to Mulish; the live prototype has the right font. Ask the team for the `.otf` files and put them in `assets/` (names are referenced in `fonts.css`).

---

## Open items

- Whether to add UTM parameters per card to https://box.theopray.com/.
- App → web sign-in handoff (open question in the ticket).
- Copy: “Choose yours” is shorter than the ticket's “Choose your TheoBox” to fit the card.
- Character lines/short names to be reviewed by Content.

Contact: César (Design) — questions in the Engineering Slack channel.
