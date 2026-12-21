# Dan Marc Llanes — Portfolio

Single-file site (`index.html`) served by a small FastHTML app (`main.py`).

```bash
uv sync
uv run python main.py   # http://localhost:5001
```

- `POST /api/audit` and `POST /api/beta` store form submissions in `data/*.jsonl` (git-ignored).
- `index.html` still works on its own (static hosting / opened as a file): forms fall back to `mailto:`.
- `POST /api/chat` powers the "Ask about Dan" chatbot with Google Gemini (`gemini-3.5-flash-lite`, then `gemini-3.1-flash-lite` if it's busy; low thinking, free tier), grounded only in `chat_knowledge.py`.

## Chatbot setup

```bash
export GEMINI_API_KEY=...   # get one at https://aistudio.google.com (Get API key)
uv run python main.py
```

- Without a key (or when the page is opened as a file / on static hosting), the chat widget answers from its built-in offline FAQ instead. Nothing breaks.
- Limits: 20 questions per visitor per 10 minutes, 800 characters per question, last 12 messages sent.
- When facts change (app status, services, contact), update `chat_knowledge.py` **and** the offline `FAQ` in `index.html`.

## Deploy on Vercel

Vercel detects the **FastHTML** preset and runs `main.py` directly (its top-level `app`).
Pushing to `main` on GitHub redeploys automatically. Or from the command line:

```bash
npx vercel login          # once
npx vercel                # preview deploy (first run links the project)
npx vercel --prod         # production deploy
```

Environment variables (Vercel → Project → Settings → Environment Variables):

- `GEMINI_API_KEY`: turns on live chatbot answers. Without it, or if the free-tier daily limit is reached, the chat uses the offline FAQ.
  On the free tier Google may use the questions to improve its products; a paid (billing-enabled) key stops that.
- `SESSION_SECRET` (optional): any long random string, for stable sessions across instances.

On Vercel, consultation (`/api/audit`) and beta form submissions are **not stored on disk** (the server's disk is
temporary). The page opens a pre-filled email to dandigital1688@gmail.com instead.
Dependencies come from `uv.lock` (`uv add <package>` updates it).
