# Cumbé Music Website - Development Guide

This document contains instructions for maintaining and updating the Cumbé Music website.

## Project Overview

- **Framework**: Astro
- **Languages**: Multilingual (English, Spanish, German)
- **Deployment**: GitHub Pages
- **Repository**: cumbe-music.github.io

## Managing Upcoming Events (Next Gigs Section)

The "Next Gigs" section has two modes:

### 1. **Active Events Mode** (showing upcoming events)
### 2. **Now Booking Mode** (invitation to ask about a date when no events are scheduled)

### How to Toggle Between Modes

**File**: `src/components/NextGigs.astro`

Change this line at the top of the component:

```javascript
// Toggle this to switch between showing upcoming events or the "now booking" invitation
const hasUpcomingEvents = true;  // Set to false for "Now Booking" mode
```

- **`hasUpcomingEvents = true`**: Displays actual upcoming events
- **`hasUpcomingEvents = false`**: Shows the "Now booking dates for 2027" card. The year is in `nextGigs.open` in the three i18n files: update it every year

### Adding a New Event

When you have a new event to add:

1. **Add the event image** to `/public/images/events/`
   - Use descriptive filename (e.g., `un-llamado-al-corazon.png`)
   - Recommended format: PNG or JPG
   - Optimal size: 1200x800px or similar aspect ratio
   - Also save a WebP version (max ~900px tall, quality ~82) next to it and reference the `.webp` in the components; the original PNGs are several MB

2. **Update translation files** (`src/i18n/en.json`, `src/i18n/es.json`, `src/i18n/de.json`)

   Add event details in the `nextGigs` section:
   ```json
   "nextGigs": {
     "title": "Next Gigs",
     "event1": {
       "name": "Event Name",
       "description": "Event description with details",
       "date": "Day, Month Date, Year • Time",
       "location": "Location • Venue Name"
     }
   }
   ```

3. **Update the event card** in `src/components/NextGigs.astro`

   Replace the existing event card HTML (around line 18-27):
   ```astro
   <a href="YOUR_EVENT_URL" target="_blank" rel="noopener noreferrer" class="event-card event-link">
     <div class="event-image-container">
       <img src="/images/events/your-image.png" alt="Event Name" class="event-image" />
     </div>
     <div class="event-content">
       <h3 class="event-name">{t('nextGigs.event1.name')}</h3>
       <p class="event-date">{t('nextGigs.event1.date')}</p>
       <p class="event-description">{t('nextGigs.event1.description')}</p>
       <p class="event-location">{t('nextGigs.event1.location')}</p>
     </div>
   </a>
   ```

4. **Set mode to active**: Ensure `const hasUpcomingEvents = true;` in `NextGigs.astro`

### After an Event Has Passed

1. **Archive the event** (optional): Move past event details to the "Past Events" section if desired.
   Past events live in the `events` array at the top of `src/components/Events.astro` (key, ISO date, `.webp` image, optional url);
   texts go in `events.eventN` in the three i18n files. Events are sorted automatically, newest first.
2. **Switch to Now Booking mode**: Set `const hasUpcomingEvents = false;` in `NextGigs.astro`
3. Or **add the next event** following the steps above

### Example: Current Event (March 22, 2026)

**Event**: Un Llamado al Corazón - International Day of Water
- **Date**: Sunday, March 22, 2026 • 10:30 - 13:30
- **Location**: Berlin Plänterwald • Spreepark Art Space
- **Image**: `un-llamado-al-corazon.png`
- **URL**: https://www.instagram.com/p/DFf1CvwI_Ip/

After March 22, 2026:
- Set `hasUpcomingEvents = false` to show the "Now booking" card
- OR add the next scheduled event

## Music Section

Songs live in `src/data/music.ts`; section texts in `music` in the three i18n files; covers (800x800 `.webp`) in `public/images/music/`. The section sits right after the hero and is the main piece of the page.

- `scene` is the drawing without its title, square, as `-900.webp` and `-1600.webp`. The bottom of the drawing fades into `#002d42`; the song title sits there.
- `:nth-child` rules in `src/components/Music.astro` adjust the framing of each drawing. Review them when adding or reordering songs.

- `youtube` is the video code (the part after `v=`). A song without a code is not shown. With no codes at all, the whole section and its menu link disappear.
- `youtubeChannel` adds the channel link and the structured data for it.
- The YouTube player loads only after a click (GDPR). Keep it that way, and keep the YouTube section of `src/pages/datenschutz.astro` in line with it.

## Soneros (lyrics)

The band's lyrics live on [Kuisi](https://kuisi.net), not here. `/soneros` and every old link under it (`src/pages/soneros/[...slug].astro`) show a notice and then redirect there. `src/data/soneros.ts` maps the old song links to their Kuisi pages; texts are in `soneros` in the three i18n files. The page is not linked from the menu and is not indexed.

## Fonts

Fonts (Montserrat Alternates for headings, Outfit for body text, Young Serif for song titles) are self-hosted in `public/fonts/` (loaded via `/fonts/fonts.css`). Do not link Google Fonts directly: loading them from Google's servers without consent is a GDPR issue in Germany.

## SEO

- Page titles and descriptions: `meta.title` (max ~60 characters) and `meta.description` (max ~155) in the three i18n files.
- Structured data for Google (band, members, genres): `jsonLd` in `src/layouts/BaseLayout.astro`. Members come from `src/data/members.ts`.
- Booking section texts: `booking` in the i18n files. Keep the facts in line with the press kit.
- The "Ask about a date" buttons open an email with a started message in the page language: text in `booking.email`, link built in `src/utils/booking.ts`.
- When adding a public page, also add it to `public/sitemap.xml`.

## Translation Files Structure

All text content is managed through JSON files in `src/i18n/`:

- `en.json` - English translations
- `es.json` - Spanish translations
- `de.json` - German translations

Always update all three files when adding new content to maintain consistency across languages.

## Development Commands

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## Deployment

The site automatically deploys to GitHub Pages when changes are pushed to the `main` branch via GitHub Actions.

## Contact

For questions or issues, contact the band through the website's contact section.
