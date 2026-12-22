# Battles and Empires (The VidCon Battle Sim)

Type a battle or an empire and watch it play out on a map: a briefing with each side's forces, then narrated scenes with fleets, armies and borders moving, then the outcome, losses and sources. Anything not yet in the library is researched by Claude, saved to the shared library and played.

Runs on Cloudflare Workers with a D1 database (`vidcon-battle-sim`, already created with its tables).

## One-time setup in Cloudflare
1. Workers & Pages → Create → Import a repository → pick this repo. Build command: leave empty. Deploy command: `npx wrangler deploy`.
2. Optional, paid: to let the site research new battles and empires itself, add a **Secret** named `ANTHROPIC_API_KEY` (Settings → Variables and Secrets). **Without it** (the free setup), the library still plays, and searches for anything new are logged on the requests board instead.
3. Optional: a variable `MODEL` to choose a different Claude model (default `claude-sonnet-5-5`).

Every push to `main` redeploys automatically.

## Requests board
Open `/admin` on the site. On the first visit you choose the admin password (or set an `ADMIN_PASSWORD` secret in Cloudflare instead). The board lists every search that wasn't in the library, how often it was asked for, and whether it has since been added. "Copy open list" copies the open ones, ready to paste to Claude so they can be built and added.

## Files
- `public/` — the app: `index.html`, `admin.html` (requests board), `world.json` (map), `seeds.json` (starter entries), `prompt.txt` (research instructions)
- `src/index.js` — API: `GET /api/entries` (library), `POST /api/research` (research, save, return; 6 per visitor per hour — or log a request when there is no API key), `/api/admin/*` (requests board)
- `schema.sql` — database tables (already applied)

## Library
`public/seeds.json` holds the built-in library (20 battles, 15 empires). It is generated from the Python files in `tools/` with `python3 tools/build.py`.
