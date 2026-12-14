# AGENTS.md — RERA Trust website

Guidance for AI coding agents (and humans) working on this project.

## What this project is

A one-page website for **RERA Trust**, a trust based in **Zimbabwe**. RERA helps people with disabilities have access to everything other people have, without depending too much on others.

Tagline (owner's words): *"Digital solutions enhancing, elevating and creating equal opportunities regardless of one's ability."*
Logo text: **RERA TRUST — Empowering Ability**

## Files

| File | Purpose |
|---|---|
| `index.html` | The whole site, **generated**. CSS and JS are inline, and the logo and sponsor logos are embedded as base64. Photos load from `images/`, so **deploy `index.html` together with the `images/` folder**. Don't edit by hand. |
| `images/` | Photos used on the page (from Wikimedia Commons, freely licensed, resized). |
| `index.src.html` | The editing source. Uses `{{LOGO}}` and `{{SPONSOR:name}}` placeholders instead of base64 strings. |
| `build.py` | Builds `index.html` from `index.src.html` (standard-library Python only). |
| `logo.png` | RERA logo (137×142 px). |
| `sponsors/` | Original sponsor logos as received. `sponsors/web/` holds the trimmed, resized, white-background copies the site uses. |
| `template/` | Screen recording of the reference design the site was adapted from. Not used by the site. |
| `AGENTS.md` | This file. |

No build tools, frameworks or dependencies. The only external resource is the Google Font **Lexend**. A small inline script handles the scroll fade-ins, the header turning solid on scroll, and the pause button on the moving words strip. The page works fully without JS.

### Building

Edit `index.src.html`, then run:

```bash
python build.py
```

It stops with an error if any `{{...}}` placeholder is left unreplaced.

### Adding a sponsor

1. Keep the original file in `sponsors/`.
2. Save a web copy as `sponsors/web/<kebab-name>.jpg`: crop the empty margins, make it at most 440×220 px, and make the background pure white (`#fff`) so it blends into the white logo tile.
3. Add an `<li>` to the sponsors list in `index.src.html` using `{{SPONSOR:<kebab-name>}}`, the image's real `width`/`height`, and the organisation's name as the visible caption.
4. Run `python build.py`.

## Page structure (top to bottom)

1. Skip link → `#main`
2. Floating pill header (fixed on desktop; scrolls away below 960px): logo + nav (About, Our heart, What we do, Projects, Sponsors, Contact, and a green **Donate** button)
3. `#top` hero: full-bleed photo (Nyanga, Eastern Highlands) with a slow zoom, "A beacon of hope. A house of refuge filled with empowering accessibility." + tagline, "Donate now" / "Explore our work" buttons, and a glass "Building right now" card listing the two projects
4. Green moving words strip (Computers, Buildings, Agriculture…) with a Pause button
5. `#about` Who we are: independence, and relieving the people who help, next to a framed photo
6. `#sponsors` Our trusted supporters: Bulawayo Eye Institute, Joshua Nkomo National Foundation, Rubiks Reno & Build, TechTrek Innovation Hub
7. `#heart` Our heart: the faith section, written to make the meaning plain: Israel was trapped at the Red Sea and God made a way (Exodus 14); people with disabilities often feel trapped and dependent; we want them to feel Jesus has answered their prayers; accessibility is that way through. Text only, with no photo, as requested by the owner.
8. `#work` What we do: Computers, Buildings, Agriculture. Computers and Agriculture use **drawn HTML/CSS mockups** instead of photos: a screen reader speaking the focused button ("SCREEN READER: Save, button…"), and a soil fertility monitoring and control dashboard marked **"Example"** (its values are illustrative, not real data). Each mockup is one `role="img"` with a descriptive `aria-label`; its inner parts are `aria-hidden`. Sizes use `cqw` units on the inner `.sr` / `.soil` wrapper so they scale with the card. Buildings uses a photo.
9. Belief panel (with photo): "The ability to solve our own problems" (local skills, not waiting for help from outside the country)
10. `#projects`: **KeysAdapt** (with a real keyboard photograph) and the **Ndebele and Shona screen reader**
11. `#donate` Donate: ways to give (bank transfer, mobile money, online), all "To be added" for now; buttons go to Contact and Sponsors
12. `#contact`: Zimbabwe, plus email and phone/WhatsApp (still to be added)
13. Footer: Donate button and a collapsible **Photo credits** list

## Content rules — read before changing any text

- **Keep the owner's language.** The owner asked that their own words and voice be kept. Don't rewrite in corporate or marketing tone. Where the meaning was unclear (as in "Our heart"), the owner asked for it to be made clear rather than quoted word for word: keep their meaning and voice.
- **Keep the faith content.** The "Our heart" section is intentional. Don't remove it, soften it or make it generic.
- **Don't invent facts.** No made-up partners, statistics, testimonials, team members, addresses or contact details. Missing info stays as a visible "To be added" placeholder.
- **Partnerships:** the owner mentioned that KeysAdapt "partners with NVIDIA." It's unconfirmed whether this means **NVIDIA** (the company) or **NVDA** (the free Windows screen reader). Don't put any partner name on the site until this is confirmed.
- "House of refugee" in the owner's notes was read as **"house of refuge"**. This is pending the owner's confirmation.

### Project descriptions

- **KeysAdapt:** software for people who are visually impaired. It helps them find keyboard shortcuts when they get stuck navigating their computer.
- **Screen reader:** a screen reader voice for Zimbabwean languages. **It has no name yet** (the page says "Name coming soon"). It is **not limited to Shona and Ndebele**: those are where it starts because that's the easiest way to get going, and the plan is to add all of Zimbabwe's official languages. Language tags in the HTML: `lang="sn"` (chiShona) and `lang="nd"` (isiNdebele).

### What the three areas mean

The site's "What we do" areas are about **accessibility software for people with disabilities**, not general public access:

- **Computers:** mainly enabling people who are **visually impaired** to use a computer on their own, without help (KeysAdapt, the screen reader). It does not mean public computer access.
- **Agriculture:** technology that lets people with disabilities **monitor their farms from their mobile phones or PCs**. That's why the software has to be accessible.
- **Buildings:** spaces everyone can enter and use. No more detail from the owner yet.

Photos and wording should communicate this context.

### Christian platform

RERA is a **Christian** platform. Keep that in mind when choosing photos: Christian imagery where faith is shown, and no imagery from other religions (for example, avoid photos taken at religious schools of other faiths or people in clearly religious dress of other faiths).

## Accessibility is non-negotiable

This is an accessibility organization, so the site has to be accessible itself. Every change must keep:

- Semantic HTML (`header`, `nav`, `main`, `section`, `article`, `footer`) and one `h1`, followed by an ordered heading hierarchy
- A working skip link
- Meaningful `alt` or `aria-label` on informative images and SVGs. Decorative images get `alt=""` or `aria-hidden="true"`
- A visible focus outline (`:focus-visible`) and keyboard access to everything
- Tap targets of at least 44px
- WCAG AA contrast in **both light and dark mode**
- Animations disabled under `prefers-reduced-motion`
- No information shown by color alone
- Layout that works at 360px width with no horizontal scrolling

Test with a screen reader (NVDA on Windows, TalkBack on Android, or VoiceOver) and keyboard-only navigation after any significant change.

## Design

- Adapted from the reference video in `template/`: floating dark pill nav with a bright green button, full-bleed dark hero with a very large white headline, light grey page, "● Label" eyebrows above each `h2`, white rounded cards, and pill buttons with arrows.
- The template's "Causes" and "Blog" items are left out until they exist.
- **Photos:** the owner asked for public photos. They come from Wikimedia Commons under CC0, CC BY or CC BY-SA. The footer credits each one (author, licence, link) and says they are illustrative, not RERA's own work. **When adding, swapping or removing a photo, update the credits list.** Alt text describes what is in the photo; don't caption stock photos as if they show RERA's projects. Replace them with real photos of RERA's work when available.
- **Donate:** there is no payment method yet. Don't invent bank details, mobile money numbers or donation links; keep "To be added" until the owner provides them.
- **Motion:** every animation (hero zoom, ticker, fade-ins, pulsing dots, sound-wave bars, floating chip) is switched off under `prefers-reduced-motion`. The ticker also has a Pause button, because moving content that lasts over 5 seconds must be stoppable (WCAG 2.2.2).
- Font: **Lexend** (chosen for readability). Body text is 17px. Headings use weight 500–600 with tight letter-spacing.
- Colors come from the logo, defined as CSS variables in `:root` using `light-dark()`:
  - `--deep` / `--teal`: teal (main brand color)
  - `--navy` `#14304d`: the hands in the logo
  - `--leaf` and `#a6e07a`: tree green, used as the accent
  - `--mist`: tinted section background (Our heart)
  - `--bg` (light grey page), `--card` (white / dark slate cards)
  - `--go` `#2fcf5b`: bright green for buttons and eyebrow dots. Always use dark text (`--go-ink`) on it; white text fails contrast.
- Sponsor logo tiles stay white in dark mode, because the logos are designed for a white background.
- Sponsor `<img>` tags use `alt=""` because the organisation's name is shown as a visible caption right below. Don't add both: screen readers would read the name twice.
- Dark mode follows the system setting (`color-scheme: light dark`), and `data-theme="light|dark"` on `<html>` overrides it.
- Each section keeps its own small `<style>` block right above its HTML. Follow that pattern.

## Open items

- [ ] Contact email and phone/WhatsApp
- [ ] Donation details: bank transfer, mobile money, online link
- [ ] Confirm NVIDIA vs NVDA for KeysAdapt
- [ ] Confirm "house of refuge"
- [ ] Higher-resolution logo (the current one is 137×142 px)
- [ ] Real photos of RERA's work to replace the illustrative stock photos (update the footer credits)
- [ ] Optional: links to each sponsor's website
- [ ] Choose hosting and a domain
