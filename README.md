# Battles and Empires (The VidCon Battle Sim)

Type a battle or an empire and watch it play out on a map: a briefing with each side's forces, then narrated scenes with fleets, armies and borders moving, then the outcome, losses and sources. Anything not yet in the library is researched by Claude, saved to the shared library and played.

Runs on Cloudflare Workers with a D1 database (`vidcon-battle-sim`, already created with its tables).

## One-time setup in Cloudflare
1. Workers & Pages → Create → Import a repository → pick this repo. Build command: leave empty. Deploy command: `npx wrangler deploy`.
2. To let the site research new battles and empires: Settings → Variables and Secrets → add a **Secret** named `ANTHROPIC_API_KEY` with an Anthropic API key (from console.anthropic.com). Without it, the library still plays but new searches show a message instead.
3. Optional: a variable `MODEL` to choose a different Claude model (default `claude-sonnet-5-5`).

Every push to `main` redeploys automatically.

## Files
- `public/` — the app: `index.html`, `world.json` (map), `seeds.json` (starter entries), `prompt.txt` (research instructions)
- `src/index.js` — API: `GET /api/entries` (library), `POST /api/research` (research, save, return; 6 per visitor per hour)
- `schema.sql` — database tables (already applied)
