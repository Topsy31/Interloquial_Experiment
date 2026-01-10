# Interloquial Prompting Experiment

**Status: SUSPENDED - Fundamental Design Flaws Identified**

**Date:** January 2026
**Tester:** Mark Turner

---

## Executive Summary

This experiment was designed to test whether interloquial prompting produces better results than alternative prompting styles. After initial implementation and critical review, **fundamental methodological flaws** have been identified that prevent the experiment from producing valid comparative results.

**Key Finding:** The experiment design cannot demonstrate a fair comparison between prompting styles due to two irreconcilable issues:

1. **Experimenter bias in iteration** — The iterative nature of interloquial prompting requires subjective judgment calls that contaminate results
2. **Task complexity mismatch** — Simple tasks do not expose the advantages of collaborative prompting approaches

This document preserves the original experiment design for reference and documents the learnings from this exercise.

---

## Critical Design Flaws

### Flaw 1: Experimenter Bias in Iteration

**The Problem:**

Interloquial prompting is inherently iterative—it involves collaborative refinement through conversation. However, iteration requires the experimenter to make subjective judgments:
- "Is this output good enough?"
- "Should I ask for changes?"
- "When is this done?"

These judgment calls inject experimenter bias *before* participants ever see the outputs. The experimenter effectively "curates" the interloquial results through their decisions about when to stop iterating.

**Why This Invalidates the Experiment:**

- If the interloquial output went through 7 iterations while minimal had 1, the experimenter has shaped the interloquial result
- Participants are rating the *final product*, not the *prompting approach*
- A skilled experimenter could make any style look good with enough iteration
- The comparison becomes "outputs the experimenter was satisfied with" rather than "outputs from different prompting styles"

**Attempted Mitigations (All Inadequate):**

| Mitigation | Why It Fails |
|------------|--------------|
| Fixed iteration count | Artificially constrains interloquial's natural workflow; doesn't represent real-world usage |
| First-response only | Removes what makes interloquial different; tests something other than the hypothesis |
| Blind iteration | Reduces but doesn't eliminate bias; someone still decides "done" |
| Token budget limits | Penalises styles differently; doesn't address core judgment issue |

### Flaw 2: Task Complexity Mismatch

**The Problem:**

Interloquial prompting's value proposition is collaborative refinement—working through ambiguity, discovering requirements, handling complexity. The chosen tasks (reading time estimator, pet poem, book illustration) are too simple to expose this advantage.

**Evidence from Initial Results:**

| Style | App Tokens | App Iterations |
|-------|------------|----------------|
| Minimal | 1,116 | 1 |
| Instruction | 1,540 | 1 |
| Interloquial | 2,680 | 2 |

All three styles produced acceptable outputs in 1-2 iterations. The minimal prompt achieved good results with the fewest tokens. There was nothing for interloquial's collaborative approach to improve upon.

**The Analogy:**

Comparing prompting styles on simple tasks is like comparing three cars on a 100-meter track. They all finish fine. You need a mountain road with switchbacks to see which handles better.

**What Would Actually Test the Hypothesis:**

Complex, ambiguous tasks where:
- Requirements aren't fully known upfront
- Trade-offs need to be navigated
- Domain knowledge needs to be surfaced
- The "right answer" isn't obvious
- Multiple iterations genuinely add value

Examples: multi-page application with state management, technical document requiring research, design system with constraints, complex data pipeline with edge cases.

### Flaw 3: Quality Dimension Accessibility

**The Problem:**

The original "code quality" dimension for app evaluation ("The underlying code appears well-structured") required technical expertise that most survey participants wouldn't have.

**Resolution:**

This was addressed by changing the dimension to "The app feels responsive and well-made"—something any user can evaluate. However, this fix doesn't address the larger design flaws above.

---

## Original Hypotheses (Now Untestable with Current Design)

**Null Hypothesis (H₀):** Prompt style has no significant effect on the efficiency or quality of AI-generated outputs. Any observed differences are due to random variation.

**Alternative Hypothesis (H₁):** Interloquial prompting (outcome-focused, plan-first, collaborative) produces higher quality results with fewer total tokens and iterations than instruction-heavy or minimal prompting styles.

**Assessment:**

The current experiment design cannot fairly test H₁ because:
1. The experimenter's iteration decisions bias interloquial results
2. Simple tasks don't create conditions where interloquial should outperform
3. Any "no significant difference" finding would be inconclusive—it wouldn't disprove interloquial prompting, only prove that simple tasks don't differentiate styles

---

## Options for Future Work

### Option A: Redesign with Complex Tasks

**Approach:** Create genuinely complex tasks where collaborative refinement has room to add value.

**Challenges:**
- Complex tasks are harder to evaluate objectively
- Increases time/cost per participant
- Still doesn't fully solve the iteration bias problem

**Potential Tasks:**
- Build a multi-page web application with authentication
- Write a technical specification document
- Design a database schema with competing requirements
- Create a marketing campaign with multiple deliverables

### Option B: Reframe the Hypothesis

**Approach:** Test a different, more testable claim.

**Alternative Hypotheses:**
- "Prompting style has minimal effect on simple, well-defined tasks"
- "For simple tasks, minimal prompting is most efficient"
- "Interloquial prompting uses more tokens for equivalent quality on simple tasks"

**Advantage:** Honest and testable with current design
**Disadvantage:** Less interesting; doesn't test interloquial's claimed strengths

### Option C: Longitudinal/Qualitative Study

**Approach:** Instead of controlled comparison, document real-world usage patterns.

**Method:**
- Track prompting behaviour across genuine projects over time
- Collect qualitative data on when each style feels appropriate
- Measure outcomes at project level, not task level

**Advantage:** Tests real-world value
**Disadvantage:** Less rigorous; harder to draw causal conclusions

### Option D: Archive and Document Learnings

**Approach:** Preserve this work as a documented learning experience.

**Value:**
- Demonstrates critical thinking about experimental design
- Provides reusable components (survey platform, analysis scripts)
- Documents the limitations of A/B testing for prompting strategies

---

## Preserved Components

The following components were built and remain functional:

### Web Survey Platform
- Consent flow with GDPR compliance
- Side-by-side evaluation interface
- Randomised output presentation
- Supabase database integration
- Statistical analysis scripts (Python)

### Generated Outputs
- 3 reading time estimator apps (one per style)
- 3 poems (one per style)
- 3 illustrations (one per style)

### Analysis Infrastructure
- Token efficiency calculations
- Kruskal-Wallis statistical tests
- Visualization generation
- Report generation

---

## Original Experiment Design (Preserved for Reference)

### Categories Tested

| Category | Output Type | Evaluation Method |
|----------|-------------|-------------------|
| **App** | Reading time estimator (web app) | Live interaction |
| **Prose** | Pet poem | Reading the text |
| **Art** | Book illustration (social media & youth) | Viewing the image |

### Prompting Styles

**Style A: Minimal**
- Brief, open-ended prompts
- Reactive corrections only
- Example: "Build me a reading time estimator."

**Style B: Instruction-Heavy**
- Detailed specifications upfront
- Technical, implementation-focused corrections
- Example: 500+ word prompt with exact requirements

**Style C: Interloquial**
- Outcome-focused, collaborative
- Requests planning before implementation
- Feedback about experience, not implementation
- Example: "I want to build X. Before you start, please plan your approach..."

### Quality Dimensions (Updated)

**App:**
- "This app works as I would expect it to" (Functionality)
- "The visual design is professional and polished" (Design)
- "The app feels responsive and well-made" (Quality)

**Prose:**
- "The meaning and message are clear" (Clarity)
- "The writing holds my attention" (Engagement)
- "The writing style feels appropriate for the subject" (Style)

**Art:**
- "The visual elements are well-arranged" (Composition)
- "The image is visually appealing" (Aesthetics)
- "The image effectively conveys the intended message" (Relevance)

### Token Results from Initial Tests

| Category | Style | Input Tokens | Output Tokens | Total | Iterations |
|----------|-------|--------------|---------------|-------|------------|
| App | Minimal | 16 | 1,100 | 1,116 | 1 |
| App | Instruction | 240 | 1,300 | 1,540 | 1 |
| App | Interloquial | 180 | 2,500 | 2,680 | 2 |
| Prose | Minimal | 8 | 125 | 133 | 1 |
| Prose | Instruction | 73 | 260 | 333 | 1 |
| Prose | Interloquial | 105 | 683 | 788 | 2 |
| Art | Minimal | 10 | 1,500* | 1,510 | 1 |
| Art | Instruction | 140 | 1,500* | 1,640 | 1 |
| Art | Interloquial | 99 | 4,880 | 4,979 | 3 |

*Art output tokens estimated at 1,500 (see Appendix C in original design)

---

## Ethical Considerations (Unchanged)

### Experiment Conduct
- Conducted by private individual, not institution
- No ethics board review
- Voluntary participation

### Data Protection (GDPR)
- Email optional
- Anonymous pseudonyms available
- Data used for analysis only
- Marketing consent separate
- 2-year retention post-publication

---

## Conclusion

This experiment revealed important limitations in how we can scientifically test prompting strategies. The core insight is that **interloquial prompting's value emerges in complexity**—and simple, controlled experiments struggle to capture this.

The work done here is not wasted:
- The survey platform is functional and reusable
- The analysis infrastructure is complete
- The critical thinking about methodology is valuable
- The documentation serves as a reference for future work

The honest conclusion is that **a different experimental design is needed** to properly test whether interloquial prompting produces better outcomes. That design would need to:
1. Use genuinely complex tasks
2. Remove or control for experimenter iteration bias
3. Measure outcomes that matter in real-world usage

---

**Document Status:** Experiment suspended. Design flaws documented. Components preserved.

**Last Updated:** January 2026
