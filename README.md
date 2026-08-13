# STFC Alliance Tournament Store Planner

A lightweight browser-based planner for the **Star Trek Fleet Command (STFC) Alliance Tournament Store**.

The app reproduces the store entries in their in-game order and lets you build a purchase plan while keeping track of the two tournament currencies:

- Alliance Tournament Credits
- Legendary Tournament Credits

## Features

- 147 store entries preserved in display order.
- Item pack quantities, prices, currencies and purchase limits.
- Quantity controls capped at each item's purchase limit.
- Automatic totals for both tournament currencies.
- Search and currency filters.
- **Mark as not needed** to disable an item's purchase counter and set its quantity to zero.
- Not-needed flags and selected quantities persist in the browser using `localStorage`.
- Optional requirement filtering for Alliance Tournament Rank (Novice → Apprentice → Adept → Expert → Master), Ops level (1–80), and Emerald Chain level (1–60).
- Unknown requirements are not guessed.
- In-game cooldown is not treated as a restriction; it means the item has already been purchased.
- Built-in Help popup explaining the planner and controls.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | Standalone web app, ready for GitHub Pages |
| `alliance_tournament_store_updated.json` | Structured store data |
| `alliance_tournament_store_updated.csv` | Spreadsheet-friendly store data including known requirements |

The app embeds its data directly so it runs as a static page without a server or external dependencies.

## Using the app

1. Open `index.html`.
2. Search for an item or filter by currency.
3. Select the number of packs you plan to purchase.
4. Mark unwanted items as **Not needed**. This persists on the current browser/device.
5. Enable **Filter by my requirements** and select your Rank, Ops and Emerald Chain levels when you want to filter based on progression.
6. Use the totals at the top to see the required currencies.

**Reset quantities** clears selected purchase quantities. **Clear “Not needed”** removes all saved not-needed flags.

## Data source

The store list and requirement information were extracted from the supplied Alliance Tournament Store screenshot/workbook. The app intentionally preserves the store's display order rather than sorting alphabetically.

## GitHub Pages

Enable GitHub Pages for the repository's `main` branch and root (`/`) directory. GitHub will then serve `index.html` as the site entry point.

## Disclaimer

This is an independent planning tool for STFC. It is not affiliated with or endorsed by Scopely.
