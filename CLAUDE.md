# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Interloquial Experiment** - A web-based experiment platform to test whether interloquial prompting produces better results than alternative prompting styles.

The experiment compares three prompting approaches:
1. **Minimal** - Brief, open-ended prompts
2. **Instruction-heavy** - Detailed technical specifications
3. **Interloquial** - Outcome-focused, collaborative, plan-first

Across three creative domains:
- **App** - Reading time estimator (web application)
- **Prose** - Pet poem (creative writing)
- **Art** - Book illustration (AI-generated image)

See `interloquial-experiment.md` for the full experiment protocol and `experiment-plan.md` for implementation details.

## Build Commands

This is a static web application - no build step required.

- **Local development**: Open `index.html` in a browser or use a local server
- **Live server**: `npx serve .` or Python: `python -m http.server 8000`

## Test Commands

- Manual testing: Follow the verification steps in `experiment-plan.md`
- Run Python analysis: `cd analysis && python analyse.py`

## Architecture

```
GitHub Pages (Static Hosting)
    ↓
index.html → consent.html → instructions.html → evaluate.html → complete.html
    ↓
Supabase (PostgreSQL Database)
    ↓
Python Analysis Scripts
```

### Key Files
- `js/app.js` - Main application logic and page routing
- `js/supabase-client.js` - Database connection and CRUD operations
- `js/randomisation.js` - Experiment randomisation logic
- `outputs/` - The 9 outputs (3 apps, 3 prose, 3 art) to be evaluated

## Key Patterns and Conventions

- **Vanilla JavaScript** - No frameworks, keep dependencies minimal
- **Single Page Application** - Route between HTML pages
- **GDPR Compliant** - Separate marketing consent, data deletion support
- **Blind Evaluation** - Participants see randomised, neutral labels

## Development Setup

1. Clone the repository
2. Create a Supabase project at https://supabase.com
3. Copy your Supabase URL and anon key to `js/supabase-client.js`
4. Run the SQL schema from `analysis/schema.sql`
5. Open `index.html` in a browser

## Database

Uses Supabase (PostgreSQL) with tables:
- `participants` - User consent and session data
- `outputs` - The 9 experiment outputs with token metrics
- `responses` - Participant ratings and feedback

## Ethical Requirements

- Marketing consent must be a separate, non-pre-ticked checkbox
- Participants can remain anonymous (auto-generated pseudonym)
- Data retained for 2 years post-publication only
- Contact email required for GDPR data requests
