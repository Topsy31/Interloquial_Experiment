# Interloquial Experiment - Web Application Plan

## Project Overview

Build a web-based experiment platform to test whether **interloquial prompting** produces better results than alternative prompting styles. Expands the original experiment from code-only to three categories:

1. **App** - Reading time estimator (live, interactive)
2. **Prose** - Written content (pet poem)
3. **Art** - AI-generated illustrations (social media & youth)

### Key Parameters

| Parameter | Value |
|-----------|-------|
| Prompting styles | 3 (Minimal, Instruction-heavy, Interloquial) |
| Categories | 3 (App, Prose, Art) |
| Total outputs | 9 (3 styles × 3 categories) |
| Output creator | Mark (controlled creation) |
| Target participants | 30-100 |
| Hosting | GitHub Pages |
| Database | Supabase (PostgreSQL) |
| Analysis | Python (separate from web app) |

---

## Experiment Flow

### 1. Welcome & Consent
- Explain the experiment purpose
- Consent form for participation
- Choice: provide contact details OR remain anonymous
- Anonymous users get auto-generated pseudonym

### 2. Instructions
- Clear explanation of what participants will do
- Scoring criteria explained upfront (Likert scale)
- Category-specific quality dimensions:
  - **App**: Functionality, Design, Code quality
  - **Prose**: Clarity, Engagement, Style
  - **Art**: Composition, Aesthetics, Relevance

### 3. Evaluation Sequence
Cycle through categories to prevent cross-comparison:
```
App (Style X) → Prose (Style Y) → Art (Style Z) →
App (Style Y) → Prose (Style Z) → Art (Style X) →
App (Style Z) → Prose (Style X) → Art (Style Y)
```

- **Fully blind**: Styles labelled with neutral identifiers (randomised per participant)
- **Randomised order**: Which style appears first is randomised
- **App evaluation**: Live embedded app + provided article to paste
- **Prose evaluation**: Display the written content
- **Art evaluation**: Display the AI-generated image

### 4. Per-Output Evaluation
For each of the 9 outputs:
- Likert scale ratings on category-specific dimensions
- Free-text opinion field

### 5. Completion
- Thank you message
- Optional: demographic questions for analysis

---

## Technical Architecture

```
┌─────────────────────────────────────────────────────┐
│                   GitHub Pages                       │
│  ┌───────────────────────────────────────────────┐  │
│  │              Static Web App                    │  │
│  │  - HTML/CSS/JS (vanilla or lightweight)       │  │
│  │  - Embedded reading time apps (iframes)       │  │
│  │  - Images for art outputs                     │  │
│  │  - Prose content display                      │  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────┐
│                    Supabase                          │
│  ┌─────────────────┐  ┌──────────────────────────┐  │
│  │   PostgreSQL    │  │      Auth (optional)     │  │
│  │                 │  │   - Anonymous sessions   │  │
│  │  - participants │  │   - Pseudonym generator  │  │
│  │  - responses    │  └──────────────────────────┘  │
│  │  - outputs      │                                │
│  └─────────────────┘                                │
└─────────────────────────────────────────────────────┘
                         │
                         ▼ (separate analysis phase)
┌─────────────────────────────────────────────────────┐
│              Python Analysis Scripts                 │
│  - Connect to Supabase                              │
│  - Statistical analysis against hypothesis          │
│  - Export results for research paper                │
└─────────────────────────────────────────────────────┘
```

---

## Database Schema

### participants
| Column | Type | Description |
|--------|------|-------------|
| id | uuid | Primary key |
| pseudonym | text | Display name (auto-generated if anonymous) |
| email | text | Optional contact |
| is_anonymous | boolean | Whether participant chose anonymity |
| consent_given | boolean | Must be true to participate |
| marketing_consent | boolean | Separate opt-in for future contact (default false) |
| created_at | timestamp | When they started |
| completed_at | timestamp | When they finished (null if incomplete) |
| style_order | jsonb | Randomised order for this participant |
| withdrawn | boolean | If participant requested data deletion |

### outputs
| Column | Type | Description |
|--------|------|-------------|
| id | uuid | Primary key |
| category | text | 'app', 'prose', 'art' |
| style | text | 'minimal', 'instruction', 'interloquial' |
| token_count_input | integer | Tokens used (your messages) |
| token_count_output | integer | Tokens used (AI responses) |
| iterations | integer | Number of exchanges |
| rework_count | integer | Corrections needed |
| content_url | text | URL to the output (app/image/prose) |

### responses
| Column | Type | Description |
|--------|------|-------------|
| id | uuid | Primary key |
| participant_id | uuid | FK to participants |
| output_id | uuid | FK to outputs |
| dimension_1_score | integer | Likert score (1-5) |
| dimension_2_score | integer | Likert score (1-5) |
| dimension_3_score | integer | Likert score (1-5) |
| free_text | text | Optional opinion |
| display_label | text | What label participant saw (e.g., "Output 2") |
| sequence_position | integer | Position in their evaluation order |
| created_at | timestamp | When submitted |

---

## Implementation Steps

### Phase 1: Setup & Content Preparation
1. Copy experiment protocol to this repo
2. Save this implementation plan as `experiment-plan.md` (experiment record)
3. Update CLAUDE.md with project scope
4. Create the 9 outputs (Mark):
   - 3 reading time apps (one per style)
   - 3 prose pieces (one per style)
   - 3 illustrations (one per style)
5. Record token counts, iterations, rework for each

### Phase 2: Database Setup
1. Create Supabase project
2. Implement database schema
3. Set up Row Level Security policies
4. Create API keys for frontend

### Phase 3: Web Application
1. Build consent & instructions pages
2. Implement randomisation logic
3. Create evaluation interface:
   - App viewer (iframe with provided article)
   - Prose viewer
   - Art viewer
4. Build Likert scale + free-text form
5. Implement data submission to Supabase
6. Add progress tracking (9 evaluations)

### Phase 4: Testing & Deployment
1. Test locally
2. Deploy to GitHub Pages
3. Test full flow with Supabase
4. Create sample article for app testing

### Phase 5: Analysis Preparation
1. Create Python analysis scripts
2. Connect to Supabase
3. Statistical analysis framework
4. Export format for research paper

---

## Files to Create

```
Interloquial_Experiment/
├── CLAUDE.md                 # Updated project docs
├── interloquial-experiment.md # Modified protocol (expanded)
├── experiment-plan.md        # This plan - saved as experiment record
├── index.html                # Main app entry
├── css/
│   └── styles.css
├── js/
│   ├── app.js               # Main application logic
│   ├── supabase-client.js   # Database connection
│   └── randomisation.js     # Order randomisation
├── pages/
│   ├── consent.html
│   ├── instructions.html
│   ├── evaluate.html
│   └── complete.html
├── outputs/
│   ├── app-minimal/         # Reading time app v1
│   ├── app-instruction/     # Reading time app v2
│   ├── app-interloquial/    # Reading time app v3
│   ├── prose/               # 3 prose pieces
│   └── art/                 # 3 images
├── analysis/
│   ├── requirements.txt
│   ├── connect.py
│   ├── analyse.py
│   └── export.py
└── docs/
    └── sample-article.txt   # Article for app testing
```

---

## Verification

1. Full flow test: consent → instructions → 9 evaluations → completion
2. Data appears correctly in Supabase
3. Randomisation working (different orders for different sessions)
4. All 3 app versions work with pasted article
5. Python scripts can connect and query data

---

## Content Specifications

### Prose Task: Pet Poem

**Style A (Minimal):**
```
Write a poem about a pet.
```

**Style B (Instruction-heavy):**
```
Write a poem about a cat that is exactly 100 words long. The poem should follow iambic pentameter with an ABAB rhyme scheme. Include sensory details about the cat's fur, eyes, and movements. Use at least three metaphors. The tone should be warm and affectionate. Structure it in four stanzas of four lines each, with a concluding couplet.
```

**Style C (Interloquial):**
```
I want to write a poem about my dog to show how much it means to me. Can you help me work this out? I'm not sure what style would work best - I want it to feel genuine, not overly sentimental. My dog is a golden retriever named Max who's been with me through some tough times.
```

### Art Task: Social Media & Youth

Theme: The potential danger of social media on the development of young minds (book illustration)

**Style A (Minimal):**
```
Create an illustration about social media affecting young people.
```

**Style B (Instruction-heavy):**
```
Create a book illustration depicting the dangers of social media on adolescent mental health. The image should show a teenager (gender-neutral, aged 13-15) with a smartphone, their face illuminated by the screen's blue light. Behind them, show contrasting imagery: on one side, shadowy figures representing comparison, anxiety, and isolation; on the other side, faded images of real-world connections they're missing. Use a muted color palette with the phone screen as the brightest element. Style: editorial illustration, suitable for a non-fiction book chapter opener. Dimensions: landscape orientation, 16:9 ratio.
```

**Style C (Interloquial):**
```
I'm working on a book about how social media affects young people's mental development. I need an illustration for one of the chapters that captures the subtle dangers - not scaremongering, but thought-provoking. I want readers to pause and reflect. What approaches might work for conveying this visually without being heavy-handed?
```

### Sample Article for Reading Time App

**Default URL:** https://www.cats.org.uk/cats-blog/keeping-your-cat-safe-in-winter

(Configurable - can be changed after testing)

### Likert Scale Statements

**App Dimensions:**
- Functionality: "This app works as I would expect it to"
- Design: "The visual design is professional and polished"
- Code quality: "The underlying code appears well-structured" (shown with code view)

**Prose Dimensions:**
- Clarity: "The meaning and message are clear"
- Engagement: "The writing holds my attention"
- Style: "The writing style feels appropriate for the subject"

**Art Dimensions:**
- Composition: "The visual elements are well-arranged"
- Aesthetics: "The image is visually appealing"
- Relevance: "The image effectively conveys the intended message"

Scale: Strongly Disagree (1) - Disagree (2) - Neutral (3) - Agree (4) - Strongly Agree (5)

---

## Ethical Considerations

### Experiment Conduct
- This experiment is conducted by a **private individual**, not a university or research institution
- No institutional ethics board review (note this limitation in any publication)
- Participation is entirely voluntary

### Data Protection (GDPR Compliance)
- Personally identifiable data (email) is optional
- Anonymous participants receive auto-generated pseudonyms
- Data stored securely in Supabase with appropriate access controls
- Data will be used solely for experiment analysis
- **Marketing consent is separate** - data will NOT be used for marketing unless participant explicitly opts in
- Participants can request data deletion at any time
- Data retention: **2 years after publication**, then deleted

### Consent Form Must Include
1. Purpose of the experiment
2. What data is collected
3. How data will be used (analysis only)
4. Right to withdraw at any time
5. GDPR rights (access, rectification, deletion)
6. Contact email for data queries: [your email - to be provided]
7. **Separate marketing opt-in checkbox** (not pre-ticked)
8. Acknowledgment that this is private research, not institutional
9. Data retention period (2 years post-publication)
