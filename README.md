# Poké Pop Vault

A static gallery of every Pokémon, Dragon Ball, How to Train Your Dragon, and Doctor Who Funko Pop! ever released — browse by series, variant, or character, and tap any Pop to see its details.

## Live site

`https://bigdaddydawg.github.io/PokemonPopVault/`

## Install on your phone (PWA)

Open the live site, then:

- **iPhone (Safari):** use the in-app **Install on iPhone** banner, or Share → **Add to Home Screen**
- **Android (Chrome):** tap **Install** when prompted, or browser menu → **Install app**

It opens fullscreen like a native app (standalone display + offline shell via service worker).

> iPhone never shows Android’s install button — Safari’s Share sheet is the only path. Open the site in **Safari**, not Chrome or Instagram’s browser.

## Owned & wishlist

Wishlists and owned lists sync to the **Family Vault** (shared Supabase hub) so phones in the family stay in sync. A local cache is kept for offline use.

- **Checkmark** — mark a Pop as owned (also removes it from the wishlist)
- **Heart** — add to wishlist
- Tabs: **Owned** and **Wishlist**, plus a catalogue **Shelf** filter (Owned / Not owned / On wishlist)

## Local

Open `index.html` via a local static server (needed so `data/cards.json` can load):

```powershell
python -m http.server 8080
```

Then visit http://localhost:8080

## Data

Pop catalog is built from a curated Pop! Pokémon checklist plus images/listings from [PriceCharting](https://www.pricecharting.com/console/funko-pop-games) and [Funko.com](https://funko.com/) into `data/cards.json`.

```powershell
python scripts/refresh_data.py
```

## Coming Soon tab

Sources of truth:
- **Upcoming waves & shop sightings:** [Funko UK](https://funko.com/gb/search?q=pokemon) Pokémon listings
- **News:** Official [Funko UK blog](https://funko.com/gb/funko-blog/)

Refresh behavior:
- When you open **Coming Soon**, the app reloads `data/coming-soon.json` and tries a **live** pull of blog headlines
- GitHub Actions also refreshes the snapshot twice a week (Sun/Wed), plus a **full catalogue refresh every Monday** — or run locally:

```powershell
python scripts/refresh_coming_soon.py
```

Then commit + push, or trigger the **Refresh Coming Soon** workflow from GitHub Actions.

## Credit

Fan project. Pokémon and Funko Pop! are trademarks of their respective owners. Not affiliated with Nintendo, The Pokémon Company, Game Freak, or Funko.
