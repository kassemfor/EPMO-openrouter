# epmo-gantt (Vite + React + Supabase)

A minimal React/Vite app that renders a Project Schedule (Gantt) page backed by Supabase `project_tasks`, with fallback data if the table is empty.

## Prereqs
- Node.js 18+ and npm
- Supabase project with:
  - `VITE_SUPABASE_URL`
  - `VITE_SUPABASE_ANON_KEY`
- Run the SQL you already applied for `public.project_tasks`.

## Quick start
1) cp .env.example .env  # set your Supabase values
2) npm install
3) npm run dev
4) Visit:
   - /                  (Home)
   - /projects          (Paste a Project UUID and navigate)
   - /projects/<YOUR_UUID>/schedule

If no tasks are found for the given project_id, the page shows fallback sample tasks.

## Notes
- The app reads tasks from `public.project_tasks` filtered by `project_id`.
- Default RLS in the SQL allows authenticated users; enable anon read in Supabase if you need public access for quick testing.
