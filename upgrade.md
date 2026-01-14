# Admin Area Upgrade Plan

## Overview

This document outlines the plan to add a comprehensive administration area to the Interloquial Experiment platform. The admin area will transform this from a single-purpose experiment into a reusable multi-experiment survey platform.

## Requirements Summary

| Requirement | Decision |
|-------------|----------|
| Authentication | Supabase Auth (email/password) |
| Scope | Multi-experiment platform |
| Question Customization | Full flexibility (any categories, questions, scales) |
| Technology | Vanilla JavaScript (no build step) |
| Output Management | Full file upload via Supabase Storage |
| Analytics | Full dashboard with charts and statistics |
| Collaboration | Single admin account |
| Deployment | Subdirectory at `/admin/` |
| Participant Management | Full (view, delete, export, GDPR) |
| Versioning | Full history with restore capability |

---

## Current Architecture

```
GitHub Pages (Static Hosting)
    ↓
index.html → consent.html → instructions.html → evaluate.html → complete.html
    ↓
Supabase (PostgreSQL Database)
    ↓
Python Analysis Scripts
```

### Current Database Tables
- `participants` - User consent and session data
- `outputs` - The 9 experiment outputs with token metrics
- `responses` - Participant ratings and feedback

### Current Limitations
- Questions hardcoded in `pages/evaluate.html`
- Single experiment only
- No admin interface
- Manual file management via git
- Analysis requires Python scripts

---

## Proposed Architecture

```
GitHub Pages (Static Hosting)
    │
    ├── /                    # Public survey interface
    │   └── (existing pages)
    │
    └── /admin/              # Protected admin area
        ├── login.html       # Supabase Auth login
        ├── dashboard.html   # Overview & analytics
        ├── experiments.html # Experiment management
        ├── questions.html   # Question/category editor
        ├── outputs.html     # Output file management
        ├── participants.html# Participant management
        ├── responses.html   # Response viewer
        ├── settings.html    # Global settings
        └── history.html     # Version history & audit log

Supabase
    ├── Auth                 # Admin authentication
    ├── Database             # Extended schema
    └── Storage              # Output files (apps, images, prose)
```

---

## Database Schema Changes

### New Tables

#### `experiments`
Primary table for multi-experiment support.

```sql
CREATE TABLE experiments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL,
    slug TEXT UNIQUE NOT NULL,          -- URL-friendly identifier
    description TEXT,
    status TEXT DEFAULT 'draft',         -- draft, active, paused, closed
    settings JSONB DEFAULT '{}',         -- contact_email, sample_article, etc.
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    published_at TIMESTAMPTZ,
    closed_at TIMESTAMPTZ
);
```

#### `categories`
Dynamic categories per experiment.

```sql
CREATE TABLE categories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    experiment_id UUID REFERENCES experiments(id) ON DELETE CASCADE,
    name TEXT NOT NULL,                  -- e.g., "app", "prose", "art"
    display_name TEXT NOT NULL,          -- e.g., "Application", "Creative Writing"
    description TEXT,
    sort_order INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

#### `questions`
Flexible question definitions.

```sql
CREATE TABLE questions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    category_id UUID REFERENCES categories(id) ON DELETE CASCADE,
    statement TEXT NOT NULL,             -- The question/statement text
    dimension_name TEXT,                 -- e.g., "Functionality", "Design"
    scale_min INTEGER DEFAULT 1,
    scale_max INTEGER DEFAULT 5,
    scale_labels JSONB,                  -- {"1": "Strongly Disagree", ...}
    sort_order INTEGER DEFAULT 0,
    is_required BOOLEAN DEFAULT true,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

#### `styles`
Configurable prompting styles per experiment.

```sql
CREATE TABLE styles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    experiment_id UUID REFERENCES experiments(id) ON DELETE CASCADE,
    name TEXT NOT NULL,                  -- e.g., "minimal", "instruction"
    display_name TEXT NOT NULL,          -- e.g., "Minimal Prompting"
    description TEXT,
    sort_order INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

#### `experiment_outputs`
Replaces current `outputs` table with experiment linkage.

```sql
CREATE TABLE experiment_outputs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    experiment_id UUID REFERENCES experiments(id) ON DELETE CASCADE,
    category_id UUID REFERENCES categories(id) ON DELETE CASCADE,
    style_id UUID REFERENCES styles(id) ON DELETE CASCADE,
    content_type TEXT NOT NULL,          -- 'iframe', 'text', 'image', 'url'
    content_url TEXT,                    -- Supabase Storage URL or external URL
    content_text TEXT,                   -- For inline text content
    metadata JSONB DEFAULT '{}',         -- token_count, iterations, etc.
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(experiment_id, category_id, style_id)
);
```

#### `version_history`
Full audit trail for all changes.

```sql
CREATE TABLE version_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    table_name TEXT NOT NULL,
    record_id UUID NOT NULL,
    action TEXT NOT NULL,                -- 'create', 'update', 'delete'
    old_data JSONB,
    new_data JSONB,
    changed_by UUID,                     -- Admin user ID
    changed_at TIMESTAMPTZ DEFAULT NOW(),
    restore_point BOOLEAN DEFAULT false  -- Marked restore points
);
```

#### `admin_users`
Admin user profiles (extends Supabase Auth).

```sql
CREATE TABLE admin_users (
    id UUID PRIMARY KEY REFERENCES auth.users(id),
    email TEXT NOT NULL,
    display_name TEXT,
    last_login TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

### Modified Tables

#### `participants` (add experiment linkage)
```sql
ALTER TABLE participants
ADD COLUMN experiment_id UUID REFERENCES experiments(id);
```

#### `responses` (add experiment linkage)
```sql
ALTER TABLE responses
ADD COLUMN experiment_id UUID REFERENCES experiments(id),
ADD COLUMN question_id UUID REFERENCES questions(id);
```

---

## File Structure

```
/admin/
├── index.html              # Redirect to login or dashboard
├── login.html              # Authentication page
├── dashboard.html          # Analytics overview
├── experiments/
│   ├── index.html          # List all experiments
│   ├── new.html            # Create experiment wizard
│   └── edit.html           # Edit experiment (loads by ID)
├── questions/
│   └── index.html          # Question/category editor
├── outputs/
│   └── index.html          # Output file manager
├── participants/
│   └── index.html          # Participant list & management
├── responses/
│   └── index.html          # Response viewer & export
├── settings/
│   └── index.html          # Global platform settings
├── history/
│   └── index.html          # Version history & restore
├── css/
│   └── admin.css           # Admin-specific styles
└── js/
    ├── admin-app.js        # Admin core logic
    ├── admin-auth.js       # Authentication handling
    ├── admin-api.js        # Supabase CRUD operations
    ├── admin-charts.js     # Chart.js integration
    ├── admin-upload.js     # File upload handling
    └── admin-history.js    # Version history utilities
```

---

## Feature Specifications

### 1. Authentication (admin-auth.js)

**Supabase Auth Integration:**
- Email/password login
- Session persistence
- Protected route middleware
- Logout functionality

```javascript
// Example auth flow
async function requireAuth() {
    const { data: { session } } = await supabase.auth.getSession();
    if (!session) {
        window.location.href = '/admin/login.html';
        return null;
    }
    return session.user;
}
```

**Security:**
- Row Level Security (RLS) policies for admin-only tables
- Service role key NEVER exposed to client
- All admin operations use authenticated user context

### 2. Dashboard (dashboard.html)

**Overview Cards:**
- Total experiments (active/draft/closed)
- Total participants across all experiments
- Total responses collected
- Completion rate percentage

**Charts (Chart.js):**
- Responses over time (line chart)
- Responses by experiment (bar chart)
- Score distribution (histogram)
- Category comparison (radar chart)

**Quick Actions:**
- Create new experiment
- View recent responses
- Export all data

### 3. Experiment Management (experiments/)

**List View:**
- Table of all experiments with status badges
- Quick actions: Edit, Duplicate, Archive, Delete
- Filter by status
- Search by name

**Create/Edit Wizard:**
1. Basic Info (name, slug, description)
2. Categories (add/remove/reorder)
3. Questions per category
4. Styles configuration
5. Settings (contact email, sample content)
6. Review & publish

**Experiment Settings:**
```javascript
{
    contactEmail: "string",
    sampleArticle: {
        url: "string",
        content: "string"
    },
    consentText: "string",
    instructionsText: "string",
    completionMessage: "string",
    allowAnonymous: true,
    requireEmail: false,
    dataRetentionDays: 730
}
```

### 4. Question Editor (questions/)

**Interface:**
- Drag-and-drop reordering
- Inline editing
- Preview mode (see how participants will see it)
- Copy questions between experiments

**Question Properties:**
- Statement text (required)
- Dimension name (optional, for grouping)
- Scale configuration (min, max, labels)
- Required/optional toggle
- Help text (optional)

**Scale Customization:**
- 1-5 (default Likert)
- 1-7 (extended Likert)
- 1-10 (NPS-style)
- Custom labels per point

### 5. Output Manager (outputs/)

**Upload Interface:**
- Drag-and-drop zone
- Progress indicator
- Preview after upload

**Supported Types:**
| Type | Upload | Display |
|------|--------|---------|
| App (HTML) | ZIP file → extracted to Storage | iframe |
| Prose | Text file or paste | Formatted text |
| Image | PNG/JPG/WebP | Image element |
| External | URL input | iframe or link |

**Metadata Editor:**
- Token count (input/output)
- Iterations count
- Rework count
- Custom fields (JSONB)

**Supabase Storage Structure:**
```
/experiments/{experiment_id}/outputs/{category}/{style}/
    ├── index.html (for apps)
    ├── content.txt (for prose)
    └── image.png (for art)
```

### 6. Participant Management (participants/)

**List View:**
- Sortable/filterable table
- Columns: Pseudonym, Email, Experiment, Status, Created, Completed
- Bulk actions: Export, Delete

**Individual View:**
- Full participant details
- All their responses
- Session timeline
- GDPR actions

**GDPR Compliance:**
- Export participant data (JSON)
- Anonymize participant (keep responses, remove PII)
- Full deletion (remove all data)
- Withdrawal flag

### 7. Response Viewer (responses/)

**Table View:**
- All responses with filtering
- Filter by: Experiment, Category, Style, Date range
- Sort by any column

**Detail View:**
- Full response with all dimension scores
- Free text feedback
- Participant info (if not anonymous)
- Timestamp and sequence position

**Export Options:**
- CSV (flat format)
- JSON (nested format)
- Excel (formatted)
- Filter before export

### 8. Analytics Dashboard

**Statistical Analysis:**
- Mean/median/stddev per style
- Kruskal-Wallis test results
- Mann-Whitney U pairwise comparisons
- Effect size calculations

**Visualizations:**
- Score distribution by style (box plots)
- Category comparison (grouped bar)
- Response timeline (line chart)
- Completion funnel

**Real-time Updates:**
- Supabase Realtime subscription
- Live response counter
- Auto-refresh charts

### 9. Version History (history/)

**Audit Log:**
- All create/update/delete operations
- Who made the change
- When it happened
- Before/after data diff

**Restore Capability:**
- View historical state of any record
- Restore to previous version
- Create named restore points
- Bulk restore (entire experiment)

**Retention:**
- Keep all history by default
- Option to archive old history
- Export history for compliance

---

## Implementation Phases

### Phase 1: Foundation (Core Infrastructure)
- [ ] Set up `/admin/` directory structure
- [ ] Create extended database schema
- [ ] Implement Supabase Auth integration
- [ ] Build admin-auth.js with route protection
- [ ] Create base admin layout and navigation
- [ ] Set up Supabase Storage bucket

### Phase 2: Experiment Management
- [ ] Build experiments list page
- [ ] Create experiment wizard (multi-step form)
- [ ] Implement category CRUD
- [ ] Implement question CRUD
- [ ] Implement style CRUD
- [ ] Add experiment status management

### Phase 3: Output Management
- [ ] Build output upload interface
- [ ] Implement Supabase Storage uploads
- [ ] Handle ZIP extraction for apps
- [ ] Build output preview system
- [ ] Implement metadata editor

### Phase 4: Participant & Response Management
- [ ] Build participants list with filtering
- [ ] Implement participant detail view
- [ ] Add GDPR action buttons
- [ ] Build responses list with filtering
- [ ] Implement response detail view
- [ ] Add export functionality

### Phase 5: Analytics Dashboard
- [ ] Integrate Chart.js
- [ ] Build overview cards
- [ ] Implement response charts
- [ ] Add statistical calculations
- [ ] Set up Supabase Realtime

### Phase 6: History & Polish
- [ ] Implement version history tracking
- [ ] Build history viewer
- [ ] Add restore functionality
- [ ] Polish UI/UX
- [ ] Comprehensive testing
- [ ] Documentation

---

## Migration Strategy

### Migrating Existing Data

1. **Create default experiment** from current hardcoded config
2. **Migrate existing participants** to link to default experiment
3. **Migrate existing responses** to link to default experiment
4. **Create categories** from current app/prose/art
5. **Create questions** from current dimensionStatements
6. **Create styles** from current minimal/instruction/interloquial
7. **Migrate outputs** to new experiment_outputs table
8. **Update public survey** to read from database instead of hardcoded values

### Migration Script (SQL)

```sql
-- Migration script outline (to be implemented)

-- 1. Create default experiment
INSERT INTO experiments (name, slug, description, status)
VALUES ('Interloquial Experiment', 'interloquial',
        'Original experiment comparing prompting styles', 'active');

-- 2. Create categories
INSERT INTO categories (experiment_id, name, display_name, sort_order)
SELECT id, 'app', 'Application', 0 FROM experiments WHERE slug = 'interloquial'
UNION ALL
SELECT id, 'prose', 'Creative Writing', 1 FROM experiments WHERE slug = 'interloquial'
UNION ALL
SELECT id, 'art', 'Artwork', 2 FROM experiments WHERE slug = 'interloquial';

-- 3. Create questions (from hardcoded dimensionStatements)
-- ... (full migration script to be generated)

-- 4. Link existing participants
UPDATE participants SET experiment_id = (
    SELECT id FROM experiments WHERE slug = 'interloquial'
);

-- 5. Link existing responses
UPDATE responses SET experiment_id = (
    SELECT id FROM experiments WHERE slug = 'interloquial'
);
```

---

## Security Considerations

### Row Level Security (RLS) Policies

```sql
-- Admin users can read/write all admin tables
CREATE POLICY "Admins can manage experiments"
ON experiments FOR ALL
USING (auth.uid() IN (SELECT id FROM admin_users));

-- Public can only read active experiments
CREATE POLICY "Public can view active experiments"
ON experiments FOR SELECT
USING (status = 'active');

-- Similar policies for all tables...
```

### API Key Management
- **Anon key**: Used by public survey (limited permissions)
- **Service key**: NEVER exposed to client
- **Admin operations**: Use authenticated user context with RLS

### Input Validation
- Sanitize all user input
- Validate file uploads (type, size, content)
- Prevent XSS in stored content

---

## Technical Decisions

### Why Vanilla JavaScript?
- Consistent with existing codebase
- No build step required
- Works with GitHub Pages
- Simpler deployment
- Easier maintenance

### Why Supabase Storage?
- Integrated with existing Supabase setup
- RLS for file access control
- CDN delivery
- Direct upload from browser
- Automatic image optimization

### Why Chart.js?
- Lightweight (~60KB)
- No dependencies
- Good documentation
- Responsive by default
- Easy to customize

---

## Estimated Complexity

| Component | Files | Complexity |
|-----------|-------|------------|
| Auth system | 2 | Medium |
| Experiment CRUD | 4 | High |
| Question editor | 2 | Medium |
| Output manager | 2 | High |
| Participant management | 2 | Medium |
| Response viewer | 2 | Low |
| Analytics dashboard | 2 | High |
| Version history | 2 | Medium |
| Database schema | 1 | Medium |
| Migration scripts | 1 | Medium |
| **Total** | **~20 files** | |

---

## Dependencies

### JavaScript Libraries (CDN)
```html
<!-- Supabase (existing) -->
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>

<!-- Chart.js for analytics -->
<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>

<!-- Optional: Date handling -->
<script src="https://cdn.jsdelivr.net/npm/dayjs@1"></script>
```

### No Build Tools Required
- All libraries loaded via CDN
- ES modules for code organization
- CSS custom properties for theming

---

## Open Questions

1. **Experiment Templates**: Should we provide pre-built experiment templates (Likert survey, A/B comparison, etc.)?

2. **Branching Logic**: Should questions support conditional display based on previous answers?

3. **Multi-language**: Should the admin support multiple languages for surveys?

4. **API Access**: Should we expose a REST API for external integrations?

5. **White-labeling**: Should experiments be brandable with custom logos/colors?

---

## Next Steps

1. Review and approve this upgrade plan
2. Create feature branch for admin development
3. Begin Phase 1: Foundation
4. Iterate with feedback

---

## Appendix: Current Hardcoded Values to Migrate

### From evaluate.html (lines 182-198)
```javascript
const dimensionStatements = {
    app: [
        "This app works as I would expect it to",
        "The visual design is professional and polished",
        "The app feels responsive and well-made"
    ],
    prose: [
        "The meaning and message are clear",
        "The writing holds my attention",
        "The writing style feels appropriate for the subject"
    ],
    art: [
        "The visual elements are well-arranged",
        "The image is visually appealing",
        "The image effectively conveys the intended message"
    ]
};
```

### From app.js
```javascript
const CONFIG = {
    contactEmail: 'experiment@interloquial.com',
    sampleArticleUrl: 'https://www.cats.org.uk/cats-blog/keeping-your-cat-safe-in-winter',
    totalEvaluations: 9
};
```

### From consent.html
- Pseudonym word lists (adjectives, nouns)
- Consent form text
- Style order generation logic
