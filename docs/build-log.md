# Job Agent Build Log

## Session 1 – Feb 25, 2026

- Initialized repo and Python virtualenv.
- Installed FastAPI, Uvicorn, Playwright, BeautifulSoup, pydantic-settings.
- Created project structure (`app/`, `playwright_adapter/`, etc.).
- Implemented:
  - Profile API (`POST/GET /profile`) with in-memory storage.
  - Job analyze API (`POST /job/analyze`) that:
    - Uses Playwright to fetch job HTML.
    - Uses BeautifulSoup to extract text.
    - Scores fit using profile skills and locations.
- Verified via Swagger UI at `/docs`.
- Pushed to GitHub: https://github.com/ketangangani2212/job-agent

## Next session – TODO

- Upgrade analyze to use an LLM for structured job parsing.
- Add endpoint to generate tailored application materials.
- Start designing the apply/automation flow.
