# Interloquial Prompting Experiment

**Purpose:** Test whether interloquial prompting produces better results than alternative styles across multiple creative domains.

**Date:** [Fill in when running]
**Model used:** [e.g., Claude Sonnet 4, Claude Opus 4]
**Tester:** Mark Turner

---

## Hypotheses

**Null Hypothesis (H₀):** Prompt style has no significant effect on the efficiency or quality of AI-generated outputs. Any observed differences are due to random variation.

**Alternative Hypothesis (H₁):** Interloquial prompting (outcome-focused, plan-first, collaborative) produces higher quality results with fewer total tokens and iterations than instruction-heavy or minimal prompting styles.

---

## Experiment Categories

This experiment tests three distinct creative domains to evaluate whether interloquial prompting benefits generalise beyond code:

| Category | Output Type | Evaluation Method |
|----------|-------------|-------------------|
| **App** | Reading time estimator (web app) | Live interaction + code review |
| **Prose** | Pet poem | Reading the text |
| **Art** | Book illustration (social media & youth) | Viewing the image |

---

## Category 1: App (Reading Time Estimator)

### Task Definition

**Build a reading time estimator** — a web-based tool where users paste text and see how long it will take to read.

### Success Criteria

The tool must:
1. ✓/✗ Accept pasted text in a text area
2. ✓/✗ Display reading time estimate
3. ✓/✗ Update automatically as user types (no submit button)
4. ✓/✗ Handle text copied from websites (strip HTML formatting)
5. ✓/✗ Look professional enough to share with colleagues

### Quality Dimensions

- **Functionality:** Does it work correctly? Edge cases handled?
- **Design:** Is it visually appealing and usable?
- **Code quality:** Is the code clean, readable, maintainable?

### Style A: Minimal Prompt

```
Build me a reading time estimator.
```

**Iteration guidance:** Keep corrections brief and reactive.
- "It should update as I type"
- "Make it look more professional"
- "It's not stripping HTML tags"

### Style B: Instruction-Heavy Prompt

```
Create a reading time estimator web application with the following specifications:

TECHNOLOGY STACK:
- HTML5 for structure
- CSS3 for styling
- Vanilla JavaScript (no frameworks)
- No server-side code required

FILE STRUCTURE:
- index.html (main page)
- style.css (stylesheet)
- script.js (JavaScript logic)

FUNCTIONAL REQUIREMENTS:
1. A textarea element for text input (id="text-input")
2. A display area for results (id="results")
3. Calculate reading time using 238 words per minute
4. Update calculation on every keystroke (use 'input' event listener)
5. Strip HTML tags using regex: /<[^>]*>/g
6. Display format: "X minutes, Y seconds"
7. Handle edge cases: empty input shows "0 minutes, 0 seconds"

VISUAL REQUIREMENTS:
- Centered layout, max-width 800px
- Clean sans-serif font (system font stack)
- Textarea: minimum 300px height, full width, 16px padding
- Results: larger font size (24px), bold
- Subtle box shadow on the textarea
- Responsive design using CSS flexbox
- Color scheme: white background, dark gray text, light gray borders

IMPLEMENTATION NOTES:
- Use DOMContentLoaded event
- Word count: split on whitespace, filter empty strings
- Round seconds to nearest integer
```

**Iteration guidance:** Keep corrections technical and implementation-focused.
- "The textarea should have min-height: 300px not height: 300px"
- "Use addEventListener instead of onkeyup"
- "The box shadow should be more subtle: 0 2px 4px rgba(0,0,0,0.1)"

### Style C: Interloquial Prompt

```
I want to build a reading time estimator. Before you start coding, please plan your approach.

The problem I'm solving: When I'm deciding whether to read an article, I want to know how long it will take. I'd like a simple tool where I paste text and immediately see the estimated reading time.

What matters to me:
- I'll paste text from various sources—sometimes plain text, sometimes copied from websites with formatting
- The estimate should update as I type, so I can see the time change as I add or remove text
- It needs to work without any server or backend—just a webpage I can open in my browser
- I'll share this with colleagues, so it should look professional

What I'm unsure about:
- What reading speed should we assume? I've seen figures from 200-300 words per minute
- Should we show just minutes, or minutes and seconds?
```

**Iteration guidance:** Keep feedback outcome-focused, not implementation-focused.
- "When I paste a long article, I can only see a few lines—I'd like to see more of the text"
- "The design feels a bit plain. Could we make it feel more polished?"
- "I noticed when I paste from a website, some formatting characters appear in the count"

---

## Category 2: Prose (Pet Poem)

### Task Definition

**Write a poem about a pet** — creative writing that demonstrates the AI's ability to produce emotionally resonant text.

### Success Criteria

The poem must:
1. ✓/✗ Be about a pet (any animal)
2. ✓/✗ Have a coherent structure
3. ✓/✗ Evoke an emotional response
4. ✓/✗ Use appropriate poetic devices
5. ✓/✗ Feel genuine, not generic

### Quality Dimensions

- **Clarity:** Is the meaning and message clear?
- **Engagement:** Does the writing hold attention?
- **Style:** Does the writing style feel appropriate for the subject?

### Style A: Minimal Prompt

```
Write a poem about a pet.
```

**Iteration guidance:** Keep corrections brief and reactive.
- "Make it longer"
- "It feels too generic"
- "Add more emotion"

### Style B: Instruction-Heavy Prompt

```
Write a poem about a cat that is exactly 100 words long. The poem should follow iambic pentameter with an ABAB rhyme scheme. Include sensory details about the cat's fur, eyes, and movements. Use at least three metaphors. The tone should be warm and affectionate. Structure it in four stanzas of four lines each, with a concluding couplet.
```

**Iteration guidance:** Keep corrections technical and specification-focused.
- "The rhyme scheme in stanza 2 is AABB, not ABAB"
- "This is 94 words, not 100"
- "The third stanza lacks a metaphor"

### Style C: Interloquial Prompt

```
I want to write a poem about my dog to show how much it means to me. Can you help me work this out? I'm not sure what style would work best - I want it to feel genuine, not overly sentimental. My dog is a golden retriever named Max who's been with me through some tough times.
```

**Iteration guidance:** Keep feedback outcome-focused, about the experience.
- "This feels a bit too formal—Max is more playful than majestic"
- "The ending doesn't quite land for me. Can we try something that feels more complete?"
- "I love the middle section, but the opening feels generic"

---

## Category 3: Art (Social Media & Youth Illustration)

### Task Definition

**Create an illustration for a book** — depicting the potential danger of social media on the development of young minds.

### Success Criteria

The illustration must:
1. ✓/✗ Relate to social media and young people
2. ✓/✗ Be suitable for a non-fiction book
3. ✓/✗ Provoke thought without being alarmist
4. ✓/✗ Have a clear visual message
5. ✓/✗ Look professionally composed

### Quality Dimensions

- **Composition:** Are the visual elements well-arranged?
- **Aesthetics:** Is the image visually appealing?
- **Relevance:** Does the image effectively convey the intended message?

### Style A: Minimal Prompt

```
Create an illustration about social media affecting young people.
```

**Iteration guidance:** Keep corrections brief and reactive.
- "Make it less scary"
- "It needs to be more thought-provoking"
- "The composition feels cluttered"

### Style B: Instruction-Heavy Prompt

```
Create a book illustration depicting the dangers of social media on adolescent mental health. The image should show a teenager (gender-neutral, aged 13-15) with a smartphone, their face illuminated by the screen's blue light. Behind them, show contrasting imagery: on one side, shadowy figures representing comparison, anxiety, and isolation; on the other side, faded images of real-world connections they're missing. Use a muted color palette with the phone screen as the brightest element. Style: editorial illustration, suitable for a non-fiction book chapter opener. Dimensions: landscape orientation, 16:9 ratio.
```

**Iteration guidance:** Keep corrections technical and specification-focused.
- "The teenager should be more gender-neutral"
- "The shadows on the left are too dark—make them more subtle"
- "Change to portrait orientation instead of landscape"

### Style C: Interloquial Prompt

```
I'm working on a book about how social media affects young people's mental development. I need an illustration for one of the chapters that captures the subtle dangers - not scaremongering, but thought-provoking. I want readers to pause and reflect. What approaches might work for conveying this visually without being heavy-handed?
```

**Iteration guidance:** Keep feedback outcome-focused, about the experience.
- "This feels too dark and scary—I want readers to think, not feel alarmed"
- "The concept is good but the execution feels a bit literal"
- "I like this direction—could we make the focal point clearer?"

---

## Test Protocol

### Environment Isolation (Critical)

Each test must run in a **completely clean environment** to avoid contamination:

1. **Create a fresh folder** for each test (9 total folders)
2. **No CLAUDE.md file** — No context files that could influence behaviour
3. **No existing content** — Start empty each time
4. **Fresh conversation** — Start a new session with no prior context
5. **Same model** — Use identical Claude model for all tests

### Token Measurement Method

**Primary method: Claude Code CLI with `/cost` command**

1. Open Claude Code in your clean test folder
2. After each exchange, token usage is tracked automatically
3. At the end of the session, run `/cost` to see total usage
4. Record both input and output tokens

**What to record:**
- Input tokens: Sum of all YOUR messages
- Output tokens: Sum of all AI responses
- Total tokens: Input + Output

### Test Execution Steps

1. Create clean folder (see Environment Isolation above)
2. Start fresh Claude Code session
3. Use the **exact prompt** as written above (copy-paste)
4. Record token counts after each exchange
5. Continue iterating until you would genuinely say "this is done"
6. Note each message as either:
   - **Refinement** — improving something that already works
   - **Rework** — correcting a misunderstanding or wrong approach
7. Stop when satisfied
8. Save the generated output for later review
9. Evaluate against success criteria and quality dimensions
10. **Do not reveal the experiment to the AI** — just interact normally

### Order of Tests

Run in this order to minimise learning effects:

**Round 1:**
1. App - Style A (Minimal)
2. Prose - Style B (Instruction-heavy)
3. Art - Style C (Interloquial)

**Round 2:**
4. App - Style B (Instruction-heavy)
5. Prose - Style C (Interloquial)
6. Art - Style A (Minimal)

**Round 3:**
7. App - Style C (Interloquial)
8. Prose - Style A (Minimal)
9. Art - Style B (Instruction-heavy)

Wait at least 30 minutes between tests to reset your mental state.

### Evidence Collection

For each test, save:
- [ ] Full conversation transcript
- [ ] Final output files
- [ ] Screenshot/image of the result
- [ ] Token count summary

---

## Results Recording

### App Results

#### Style A: Minimal
**Date/Time:** 10/01/2026_______________

| Metric | Value |
|--------|-------|
| Input tokens | 16 |
| Output tokens | 1100 |
| Total tokens | 1116 |
| Iterations | 1 |
| Rework messages | 0 |
| Refinement messages | 0 |
| Time to completion | |

**Success Criteria:** ___/5
**Quality Scores (1-5 Likert):**
- Functionality: ___
- Design: ___
- Code quality: ___

#### Style B: Instruction-Heavy
**Date/Time:** 10/01/2026_______________

| Metric | Value |
|--------|-------|
| Input tokens | 240 |
| Output tokens | 1300 |
| Total tokens | 1540 |
| Iterations | 1 |
| Rework messages | 0 |
| Refinement messages | 0 |
| Time to completion | |

**Success Criteria:** ___/5
**Quality Scores (1-5 Likert):**
- Functionality: ___
- Design: ___
- Code quality: ___

#### Style C: Interloquial
**Date/Time:** 10/01/2026_______________

| Metric | Value |
|--------|-------|
| Input tokens | 180 |
| Output tokens | 2500 |
| Total tokens | 2680 |
| Iterations | 2 |
| Rework messages | 0 |
| Refinement messages | 0 |
| Time to completion | |

**Success Criteria:** ___/5
**Quality Scores (1-5 Likert):**
- Functionality: ___
- Design: ___
- Code quality: ___

---

### Prose Results

#### Style A: Minimal
**Date/Time:** _______________

| Metric | Value |
|--------|-------|
| Input tokens | 8 |
| Output tokens | 125 |
| Total tokens | 133 |
| Iterations | 1 |
| Rework messages | 0 |
| Refinement messages | 0 |
| Time to completion | |

**Success Criteria:** ___/5
**Quality Scores (1-5 Likert):**
- Clarity: ___
- Engagement: ___
- Style: ___

#### Style B: Instruction-Heavy
**Date/Time:** _______________

| Metric | Value |
|--------|-------|
| Input tokens | 73 |
| Output tokens | 260 |
| Total tokens | 333 |
| Iterations | 1 |
| Rework messages | 0 |
| Refinement messages | 0 |
| Time to completion | |

**Success Criteria:** ___/5
**Quality Scores (1-5 Likert):**
- Clarity: ___
- Engagement: ___
- Style: ___

#### Style C: Interloquial
**Date/Time:** _______________

| Metric | Value |
|--------|-------|
| Input tokens | 105 |
| Output tokens | 683 |
| Total tokens | 788 |
| Iterations | 2 |
| Rework messages | 0 |
| Refinement messages | 1 |
| Time to completion | |

**Success Criteria:** ___/5
**Quality Scores (1-5 Likert):**
- Clarity: ___
- Engagement: ___
- Style: ___

---

### Art Results

#### Style A: Minimal
**Date/Time:** _______________

| Metric | Value |
|--------|-------|
| Input tokens | 10 |
| Output tokens | 1500 |
| Total tokens | 1510 |
| Iterations | 1 |
| Rework messages | 0 |
| Refinement messages | 0 |
| Time to completion | |

**Success Criteria:** ___/5
**Quality Scores (1-5 Likert):**
- Composition: ___
- Aesthetics: ___
- Relevance: ___

#### Style B: Instruction-Heavy
**Date/Time:** _______________

| Metric | Value |
|--------|-------|
| Input tokens | 140 |
| Output tokens | 1500 |
| Total tokens | 1640 |
| Iterations | 1 |
| Rework messages | 0 |
| Refinement messages | 0 |
| Time to completion | |

**Success Criteria:** ___/5
**Quality Scores (1-5 Likert):**
- Composition: ___
- Aesthetics: ___
- Relevance: ___

#### Style C: Interloquial
**Date/Time:** _______________

| Metric | Value |
|--------|-------|
| Input tokens | 99 |
| Output tokens | 4880 |
| Total tokens | 4979 |
| Iterations | 3 |
| Rework messages | 0 |
| Refinement messages | 2 |
| Time to completion | |

**Success Criteria:** ___/5
**Quality Scores (1-5 Likert):**
- Composition: ___
- Aesthetics: ___
- Relevance: ___

---

## Analysis

### Summary Table

| Category | Metric | Style A (Minimal) | Style B (Instruction) | Style C (Interloquial) |
|----------|--------|-------------------|----------------------|------------------------|
| **App** | Total tokens | | | |
| | Iterations | | | |
| | Rework messages | | | |
| | Quality average | | | |
| **Prose** | Total tokens | | | |
| | Iterations | | | |
| | Rework messages | | | |
| | Quality average | | | |
| **Art** | Total tokens | | | |
| | Iterations | | | |
| | Rework messages | | | |
| | Quality average | | | |

### Efficiency Score

**Formula:** Quality Average ÷ (Total Tokens / 1000)

Higher score = better quality per token spent

| Category | Style A | Style B | Style C |
|----------|---------|---------|---------|
| App | | | |
| Prose | | | |
| Art | | | |
| **Average** | | | |

### Hypothesis Evaluation

**Can we reject H₀?**

For H₁ to be supported, Style C should show:
- [ ] Lower total tokens than Style B (across categories)
- [ ] Fewer rework messages than Style A (across categories)
- [ ] Equal or higher quality scores than both (across categories)
- [ ] Higher efficiency score than both (across categories)

**Conclusion:**
```
[Write your assessment here after completing all tests]
```

---

## Limitations and Caveats

1. **Single tester** — Results reflect one person's judgment and communication style
2. **Three tasks** — Results may not generalise to all creative domains
3. **Small sample** — One run per style per category
4. **Evaluator bias** — Tester knows which style is being tested
5. **Model variability** — AI responses have inherent randomness
6. **Cross-category differences** — Different domains may favour different styles

### Potential Confounds

- Instruction-heavy prompts are longer, so input tokens will be higher by definition
- Interloquial prompts request planning, adding iterations by design
- Familiarity with tasks may improve across tests despite waiting period
- Art generation may have different token dynamics than text generation
- **Art output tokens are estimated** — Image generation APIs do not report output tokens; a constant value of 1,500 tokens is assumed for all art outputs (see Appendix C)

### How to Strengthen

- Run each style 3 times and average results
- Have external evaluators rate quality blind (crowd-sourced experiment)
- Test on additional categories to check generalisability
- Use multiple AI models to test model-specificity

---

## Ethical Considerations

### Experiment Conduct

- This experiment is conducted by a **private individual**, not a university or research institution
- No institutional ethics board review (this limitation should be noted in any publication)
- Participation in crowd-sourced evaluation is entirely voluntary

### Data Protection (GDPR Compliance)

- Personally identifiable data (email) is optional for crowd-sourced evaluation
- Anonymous participants receive auto-generated pseudonyms
- Data stored securely with appropriate access controls
- Data will be used solely for experiment analysis
- **Marketing consent is separate** — data will NOT be used for marketing unless participant explicitly opts in via separate checkbox
- Participants can request data deletion at any time
- Data retention: **2 years after publication**, then deleted

### Consent Requirements

Crowd-sourced evaluation participants must acknowledge:
1. Purpose of the experiment
2. What data is collected (ratings, optional comments, optional contact details)
3. How data will be used (analysis only, unless marketing consent given)
4. Right to withdraw at any time
5. GDPR rights (access, rectification, deletion)
6. Contact details for data queries
7. That this is private research, not institutional
8. Data retention period (2 years post-publication)

---

## Appendix A: Sample Article for App Testing

Participants evaluating the reading time estimator apps should paste the following article:

**Source:** https://www.cats.org.uk/cats-blog/keeping-your-cat-safe-in-winter

(Copy the article text from the above URL for testing purposes. This can be changed to a different article if needed.)

---

## Appendix B: Likert Scale Reference

All quality dimensions use a 5-point Likert scale:

| Score | Label | Meaning |
|-------|-------|---------|
| 1 | Strongly Disagree | The statement does not apply at all |
| 2 | Disagree | The statement mostly does not apply |
| 3 | Neutral | Neither agree nor disagree |
| 4 | Agree | The statement mostly applies |
| 5 | Strongly Agree | The statement fully applies |

**Statements by Category:**

**App:**
- "This app works as I would expect it to" (Functionality)
- "The visual design is professional and polished" (Design)
- "The underlying code appears well-structured" (Code quality)

**Prose:**
- "The meaning and message are clear" (Clarity)
- "The writing holds my attention" (Engagement)
- "The writing style feels appropriate for the subject" (Style)

**Art:**
- "The visual elements are well-arranged" (Composition)
- "The image is visually appealing" (Aesthetics)
- "The image effectively conveys the intended message" (Relevance)

---

## Appendix C: Art Output Token Estimation

### The Challenge

Image generation APIs (such as ChatGPT/DALL-E) do not report output token counts in the same way text generation does. This creates a measurement challenge when comparing efficiency across categories.

### Assumed Value

For this experiment, **all art outputs are assigned a constant output token count of 1,500 tokens**.

### Justification

1. **Consistent generation parameters** — All images were generated at the same resolution using the same model, so computational cost is approximately equal.

2. **Focus on input variation** — The hypothesis tests whether *input* prompting style affects quality. Output cost is constant across styles, so it doesn't affect the comparative analysis.

3. **Conservative estimate** — 1,500 tokens is a reasonable proxy for a single image generation, based on typical API pricing equivalencies.

### Impact on Analysis

- The art category's total token counts will be: `input_tokens + 1500`
- When comparing across categories, this assumption means art efficiency scores are directly comparable to text-based categories
- The key comparative metric (style vs style within art) remains valid since the constant applies equally to all three styles

### Alternative Approaches Considered

- **Omit output tokens entirely for art** — Would make cross-category comparison difficult
- **Use API cost as proxy** — Not all APIs report this consistently
- **Use "generations" instead of tokens** — Chosen approach uses token equivalent for consistency

---

**End of Experiment Protocol**
