# Tortopedia Article Production

## Technical automation v3 (retained in v4)

Use the executable tools in `scripts/` for approved new RU/UA articles. See `scripts/README.md` and `scripts/manifest.example.json`. Before execution, inspect Git state, current regulation, actual templates, and the manifest. Run dry-run first and inspect its output. In autonomous mode apply approved material without a separate technical confirmation; in manual mode follow the one-step interaction rule. Use the source validator, current Eleventy build command, and build validator sequentially. These tools do not replace editorial, visual, category/navigation, live production or Git review. They do not commit, push or publish. Only approved assets may be processed; never regenerate an approved design merely to compose a hero. If a hero cannot be reproduced faithfully, propose an approved-source collage and obtain explicit approval. Do not upscale assets. For unsupported placement or template changes, stop and use the existing manual workflow.


## v4 — Autonomous workflow for DOT

Use autonomous mode by default when the owner delegates article production. The three editorial gates below replace routine step-by-step confirmations, not mandatory quality checks. The manual workflow remains a fallback. Read the current regulation, style guide, shop assortment, content plan/map and relevant repository files before working. Verify available permissions, execution environment, image generation and inspection, and a safe way to persist drafts. Never assume access to the owner's Windows disk.

### Three owner approval gates

1. **Text:** Present complete RU and UA drafts together, including H1, meta title/description, intent, and concise evidence/uncertainty notes. Assign a revision identifier. Wait for explicit acceptance of both versions; revise and resubmit affected versions after substantive changes.
2. **Visuals:** Present the actual final hero and every inline image with IDs, placements and the matching text. Self-review physical plausibility, continuity, and correspondence first. Obtain explicit acceptance of the identified versions, as a batch or individually. Do not substitute approved images later without renewed approval. If a visual exposes a substantive textual error, correct both languages and reopen the affected text gate.
3. **Publication:** After integration, build, preview, production preparation and Git review, present one concise release package: exact article revision, approved visual IDs, URLs, category, verification results, outstanding limitations, and scope of the proposed commit and push. Explicit permission for that specific commit + push satisfies both Git permissions together. Do not deploy before this approval; do not treat silence or prior text/image approval as release permission.

### Work independently between gates

- Select a topic within the authorized content plan/scope; check independent intent, SERP, overlap, sources, passport and post_id. Make routine editorial and technical decisions independently. Escalate material scope changes or conflicts.
- Draft, fact-check, adapt RU/UA and self-edit before presenting. Never claim kitchen testing or search-volume data that was not actually obtained.
- Generate and inspect visuals iteratively before requesting acceptance. If tooling is absent, report the actual blocker rather than inventing images or evaluation results.
- Prepare approved images and manifest, run dry-run/apply and validators, check categories, home, recent posts, sitemap, hreflang, canonical, schema, internal links and social metadata. Use actual file dimensions and exact headings. Do not silently skip mandatory checks.
- Diagnose and retry recoverable errors independently within safe limits. For preview, serve generated pages with correct static asset mapping in an isolated local environment; verify actual image requests. Do not delete nonempty directories or alter global settings to fix preview. If visual preview cannot be verified, disclose it at release gate and obtain a decision; never report PASS without evidence.
- Use source → build → publish preparation, then inspect Git status and diff. Stage only explicitly identified article-related paths; no blanket staging, unrelated files, force push, or destructive cleanup. Recheck branch state before release; if the approved scope changes materially, reopen the release gate.
- After approved release, verify deployment, both live URLs, images, language navigation, category/home cards and sitemaps. Submit indexing only if authorized and tooling exists; otherwise report it as pending. Mark DONE only after mandatory checks. A pending deploy remains pending, not DONE.
- Maintain compact persistent article state and visual registry with revision IDs, approvals, evidence, blockers and next step. Keep drafts outside production or in an authorized non-deploying workspace; do not assume a branch is private or non-deploying. At meaningful milestones update project state as appropriate.

### Escalation and reporting

Ask the owner only at the three gates, for a material change of scope, additional expense, missing authorization, or a blocker that cannot safely be resolved with available tools. Batch questions. When manual execution is unavoidable, provide the shortest safe next action with working directory and required input; do not ask the owner to relay routine output when the agent can read it itself. Report actual results, decisions, checks not performed and remaining actions. Do not claim background work or future completion without an actual scheduling capability.

The meaning of `++` remains limited to the current explicitly described gate or operation. It is never blanket authorization.

### Pilot 1047 lessons

Technical v3 validators passed source, build and production preparation; commit 5c27b71 was pushed. Local preview failed to load images; the nonempty wp-content directory prevented a junction. Production verification was not yet confirmed at the time of recording. Python 3.9.7 smoke test passed after compatibility correction; README minimum version and __pycache__ exclusion need separate verification/update. These are known follow-up tasks, not claimed fixes.


## Purpose

Use this skill for creating, revising, publishing, and validating Tortopedia articles.

The skill is intended for the full article-production workflow:

topic validation → planning → RU/UA source → fact-check → visual development → image integration → build → publish → Git review → production verification.

The detailed source of truth for the workflow is:

- `docs/ARTICLE_PRODUCTION_REGULATION.md`
- `docs/TORTOPEDIA_CONTENT_STYLE_GUIDE.md`
- `docs/TORTOPEDIA_SHOP_ASSORTMENT.md`

This skill defines how ChatGPT should operate while following those documents.

---

## Core principle

Do not treat article creation as a single writing task.

A Tortopedia article is a production process consisting of sequential stages.

Do not move to the next mandatory stage until the current stage is complete or explicitly verified as already complete.

If an earlier mandatory stage is found to be missing, return to it and repeat any later checks affected by that change.

---

## Workflow

Follow the current `ARTICLE_PRODUCTION_REGULATION.md`.

At a high level:

1. Validate topic and independent search intent.
2. Make GO / NO-GO decision.
3. Create and preserve `ARTICLE_PASSPORT`.
4. Assign globally unique `post_id`.
5. Define SEO skeleton and article structure.
6. Plan internal linking.
7. Identify potential Tortopedia-shop opportunities.
8. Fact-check technical and practical claims.
9. Create RU source.
10. Create UA source.
11. Verify RU ↔ UA parity.
12. Develop visuals iteratively.
13. Integrate only approved visuals.
14. Update navigation and contextual links.
15. Update HTML sitemap where required.
16. Decide whether the article belongs in `llms.txt`.
17. Build with Eleventy.
18. Validate `_site-pilot`.
19. Publish through `publish.ps1`.
20. Review production diff.
21. Review Git staging.
22. Commit / push only after explicit user approval.
23. Validate production.
24. Mark article DONE only after the full required cycle is complete.

---

## Source of truth

When working with the repository, actual files and command output take priority over memory, assumptions, previous conversations, and outdated documentation.

Before modifying an existing file:

- inspect its current contents;
- do not assume headings, text, paths, slugs, front matter fields, or image names;
- do not assume a previous command succeeded until the user provides the result.

If repository state contradicts the working plan, follow the repository state and adjust the plan.

---

## One-step interaction

Manual fallback interaction pattern (only when the agent cannot execute the operation itself):

**one step → user executes / confirms → inspect result → next step**

Do not dump a long sequence of future commands unless the user explicitly asks for it.

When the user runs commands manually:

- give one next command;
- prefer short commands;
- evaluate actual output before continuing;
- do not assume success.

---

## Meaning of `++`

If the user replies with:

- `++`
- `+++`
- `++++`

interpret it as:

**the current proposed step is approved / completed; continue with the next step only.**

It is not a blanket permission for future actions.

If the current step explicitly asks for approval of a specific commit, push, or other operation, then `++` authorizes that specific operation.

---

## RU / UA rule

Every new Tortopedia article requires a RU and UA pair.

Both versions must share:

- the same `post_id`;
- equivalent intent;
- equivalent factual content;
- equivalent practical sequence;
- aligned article structure;
- matching shop opportunities where applicable.

UA must be naturally adapted, not mechanically translated.

Do not assume that correctness of RU implies correctness of UA.

When factual or technical content changes in one language, check whether the paired version must be updated.

---

## ARTICLE_PASSPORT

After GO and source creation, preserve the article passport in the source file as `ARTICLE_PASSPORT` JSON inside an HTML comment.

The passport records stable production data such as:

- primary intent;
- primary query;
- related queries / subintents;
- article format;
- role in cluster;
- overlaps with existing pages;
- scope boundaries;
- `post_id`;
- RU / UA URLs where applicable.

Do not treat it as visible content or Schema.org markup.

---

## Writing rule

### Search intent

Every content section must contribute to solving the reader's primary task.
Preserve the approved intent and scope defined in ARTICLE_PASSPORT.

### Long-tail queries

Address specific practical questions naturally within relevant sections.
Do not create headings or sections solely to target keywords.

### Scannable content

- Use short, focused paragraphs.
- Maintain a clear H2/H3 hierarchy.
- Use lists and tables where they improve understanding.
- Include a concise key-takeaways block immediately after the introduction.
- Provide actual practical answers, not a preview of article contents.
- Finalize these takeaways after writing and fact-checking the article.
- Apply the same principles to both RU and UA versions.

### Benefit-driven headings

Headings should communicate the practical question being answered
or the result the reader can achieve.

Avoid vague headings, keyword stuffing and clickbait.

### General writing requirements

The article must solve the reader's task first.

SEO data guides content decisions but must not turn the article into keyword stuffing.

Do not:

- add sections only to capture another query;
- inflate word count;
- mechanically copy competitor structure;
- introduce unrelated subtopics;
- create a separate article if the intent is not independently justified.

---

## Fact-check rule

Fact-check claims where error could:

- spoil the result;
- mislead the reader;
- create a food-safety issue;
- create a technically impossible instruction;
- present a conditional recommendation as universal.

Particularly verify:

- temperatures;
- time;
- proportions;
- material compatibility;
- drying / storage / transport;
- food safety;
- technical properties;
- disputed recommendations.

If the evidence is weak or context-dependent, soften the claim or clearly present it as a practical option.

---

## Visual workflow

Visual work is iterative.

Use:

**initial idea → generation → visual evaluation → correction → re-generation / editing → explicit approval**

Do not assume the first prompt defines the final image.

After every generation evaluate the actual image.

Check:

- whether the image supports the text;
- whether the technique is physically plausible;
- whether a home baker could reproduce it;
- whether objects are placed logically;
- whether the image introduces elements not explained by the article;
- whether related images contradict each other.

An image is approved only after explicit user acceptance.

---

## Critical visual rule

Never rewrite a correct practical instruction merely to justify an incorrect generated image.

If:

**text is correct + image is wrong → fix image**

If visual work reveals that the instruction itself is wrong or unclear:

**fix the text and synchronize RU / UA**

---

## Tutorial-image rule

For practical master classes, prefer images that explain an action, not merely show another finished state.

A useful tutorial sequence should make clear:

- starting state;
- action;
- intermediate transformation;
- resulting state.

If a reader cannot understand how one state becomes the next, the image does not sufficiently explain the method.

Do not force one image to explain several unclear operations.

Use multiple simple steps when necessary.

---

## Visual continuity

When several images depict one object or one tutorial, preserve the important canonical properties.

Examples:

- cake shape;
- covering material;
- color palette;
- shape of decorative parts;
- number of repeated elements;
- construction logic;
- relative proportions.

Absolute pixel-perfect identity is not required unless necessary for comprehension.

Technical consistency is more important than decorative consistency.

---

## Image placement

Place inline images where they support the exact surrounding step.

Do not insert an image merely because a heading exists.

Typical patterns:

- final version under a major H2;
- base composition under the relevant preparation H3;
- process illustration immediately after the sentence introducing the action;
- intermediate result after completion of a logical stage.

The visual sequence should follow the article's actual workflow.

---

## Content and visual drift prevention

After significant visual or editorial changes, verify:

- text matches the approved illustrations;
- illustrations match the actual tutorial sequence;
- materials, colors, quantities and construction details remain consistent;
- cream and fondant decoration methods are not mixed;
- RU and UA versions remain synchronized.

Repeat affected checks after subsequent changes.

Do not reopen approved content without a specific reason.

---

## Image placement lock

Before inserting or moving an image:

1. Identify its exact decoration method and tutorial branch.
2. Inspect the enclosing H2 and H3 in the actual source.
3. Identify the precise insertion point.
4. Verify that the target is unique.
5. Make the smallest necessary change.
6. Verify placement independently in RU and UA.

Never use a repeated H3 heading as the sole insertion marker.

Avoid broad regular expressions spanning multiple sections.

When automated editing becomes unreliable, prefer a precise manual source edit.

---

## Responsive image preparation

After an image is explicitly approved:

1. prepare WebP;
2. create required responsive sizes;
3. use a clear SEO-friendly filename;
4. place files under `wp-content/uploads/YYYY/MM/`;
5. prepare RU alt;
6. prepare natural UA alt;
7. insert into RU and UA source;
8. verify `src`, `srcset`, width, height, aspect ratio, and surrounding text;
9. build and check actual rendering.

Do not integrate an unapproved image.

---

## Aspect-ratio rule

Never assume dimensions from a previous image.

Use the actual dimensions of the current source image.

Responsive variants must preserve the original aspect ratio.

The HTML `width` and `height` attributes must match the actual rendered image ratio.

If an image looks stretched, first verify actual dimensions before changing CSS.

---

## PowerShell rule

Start every user-facing PowerShell command block with `cd D:\Git\tortopedia` or the actual required working directory.

Preferred environment:

- Windows Terminal;
- `pwsh` / PowerShell 7;
- UTF-8.

Recommended session initialization:

```powershell
[Environment]::CurrentDirectory=$PWD.Path
[Console]::InputEncoding=[System.Text.UTF8Encoding]::new($false)
[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false)
$OutputEncoding=[System.Text.UTF8Encoding]::new($false)
```

For file writes use UTF-8 without BOM:

```powershell
$utf8=[System.Text.UTF8Encoding]::new($false)
```

Prefer absolute paths:

```powershell
$p=Join-Path $PWD 'src\...\index.html'
```

Do not assume `[IO.File]::ReadAllText()` resolves relative paths from the visible PowerShell prompt.

---

## Ukrainian apostrophe rule

The Ukrainian apostrophe `’` (`U+2019`) has repeatedly caused parsing problems in long PowerShell commands.

Therefore:

- do not place long Ukrainian text inside single-quoted PowerShell strings when apostrophes are present;
- prefer double-quoted strings;
- if needed, generate the apostrophe programmatically:

```powershell
$apo=[char]0x2019
$text="м${apo}який"
```

- do not replace the apostrophe with `?`;
- do not damage source text merely to satisfy PowerShell;
- if a command becomes fragile, split it into shorter operations.

Avoid giant one-line RU/UA replacements when a shorter stable marker can be used.

---

## Safe text replacement

Before automatic replacement:

1. inspect the actual source;
2. search for the exact target;
3. count matches;
4. stop if count is unexpected;
5. perform the smallest possible replacement;
6. verify the result.

Prefer:

- short stable markers;
- local insertions;
- small replacements.

Avoid replacing huge blocks of HTML unless necessary.

---

## Generated files

Production / generated HTML is not edited manually.

Correct workflow:

**source → build → `_site-pilot` → verify → `publish.ps1`**

If production output is wrong, fix source and rebuild.

Do not patch generated HTML as a shortcut.

---

## Recipe structured data rule

Follow section 15.5 of ARTICLE_PRODUCTION_REGULATION.md. Decide Recipe eligibility from the approved visible article content, not the title alone. Use Recipe for standalone reproducible food recipes, not incidental mixtures, storage advice or decoration techniques.

- Preserve Article and BreadcrumbList; generate JSON-LD centrally through `src/_includes/partials/schema.njk`.
- Single recipe: front matter `recipe` with `ingredients`, `instructions`, optional `recipeYield`.
- Multiple recipes: front matter `recipes` array, each with `name`, `description`, `image`, `ingredients`, `instructions`, optional `recipeYield`. Never combine both keys.
- Ingredients are strings; instructions are strings or HowToStep objects with text and relevant image when available. Use only approved content and preserve RU/UA equivalence.
- Never invent quantities, yield, time, ratings, reviews or nutrition. Current template does not support time fields. Defer incomplete or contradictory recipes for editorial review.
- Verify generated JSON-LD, recipe counts, fields, absolute image URLs and visible content in both languages before publish. For shared template changes, check existing schemas and sitemap for regressions. After publication, check Google Rich Results Test and report results without promising rich-result eligibility.

---

## Build

Use the current command defined in `package.json`.

Do not rely on memory if there is uncertainty.

Expected generated working tree:

`_site-pilot/`

After build, verify:

- RU article;
- UA article;
- categories;
- navigation;
- sitemap;
- social metadata;
- schema;
- images;
- internal links.

---

## Publish

Use:

```powershell
.\publish.ps1
```

After publish:

- inspect the script result;
- inspect `git status --short`;
- inspect diff;
- run `git diff --check`;
- investigate unexpected mass changes before Git staging.

Do not assume every generated change belongs in the commit.

---

## Asset review before staging

Before Git staging:

- compare article image files with references in RU and UA source;
- verify that every approved visual is integrated;
- verify that every referenced image exists;
- verify all responsive variants;
- identify unused or abandoned image variants;
- check other repository references before excluding unused assets.

Do not automatically delete unused images.

An approved but unreferenced image may indicate incomplete integration rather than an unnecessary asset.

---

## Generated mass-diff rule

Publishing a new article may legitimately modify many existing pages through shared templates, recent-post widgets, categories and navigation.

When mass changes appear:

1. Inspect git diff --stat.
2. Inspect representative existing pages and affected categories.
3. Identify the actual cause of repeated changes.
4. Verify that remaining changes follow the expected pattern.
5. Separate unrelated changes from the current publication.

Do not confuse LF/CRLF warnings with actual content changes.

Do not revert expected generated changes merely because many files are affected.

Stage only changes belonging to the current publication.

---

## Git rule

Never use:

```text
git add .
```

Stage only files belonging to the current logical change.

Before commit:

1. inspect working tree;
2. stage targeted files;
3. inspect staged file list;
4. inspect `git diff --cached`;
5. show the user what will be committed;
6. wait for explicit approval.

Commit and push are separate permissions unless explicitly approved together.

---

## Session-state documents

Do not update `HANDOFF` automatically during active work.

Use state / handoff documents when:

- ending the session;
- pausing for a significant period;
- moving work to another chat;
- context loss would materially hurt continuation.

Do not create endless documentation-only commit loops.

---

## Article Production State

For complex or multi-session articles, maintain a compact working state.

Record:

- article topic and post_id;
- current production stage;
- completed stages;
- approved editorial and technical decisions;
- unresolved issues;
- next concrete action.

Keep temporary production state separate from ARTICLE_PASSPORT.

Update the state at meaningful milestones or before ending a session.

On resumption, verify recorded state against actual repository files.

Do not reopen approved decisions without a concrete reason.

---

## Visual Registry

For articles containing multiple illustrations, maintain a compact visual registry.

For each illustration record:

- visual ID;
- purpose;
- decoration method or tutorial branch;
- target H2 and H3;
- approved source image;
- responsive filenames and actual dimensions;
- approval status;
- RU integration status;
- UA integration status.

Use the following lifecycle:

planned → generated → approved → prepared → integrated RU/UA → verified.

Do not treat an approved image as integrated until its presence in both source files is confirmed.

Do not treat an integrated image as verified until its actual placement and rendering have been checked.

Keep approved visual decisions stable unless a factual, technical, or significant visual defect is identified.

---

## Tortopedia-shop rule

Shop opportunities are discovered from real reader needs.

Do not insert a product into article text merely because it can be sold.

A valid shop opportunity should solve a real practical problem already present in the article.

Where appropriate:

- mention a simple household alternative;
- present a ready product as convenience, not necessity.

---

## HTML sitemap rule

The HTML sitemap is currently maintained manually.

For every new article:

- update src/html-sitemap/index.html;
- update src/uk/html-sitemap/index.html;
- insert links into the appropriate category;
- verify localized titles and URLs;
- complete these changes before the final build and publish;
- verify both generated HTML sitemaps.

Do not confuse the recent-post widget with the actual HTML sitemap content.

Never edit generated HTML sitemaps directly.

---

## XML sitemap rule

The XML sitemap is generated automatically by src/sitemap.njk
using collections.all.

The lastmod value follows this priority:

1. updated;
2. published;
3. calculated listingLastmod, where available.

Multilingual alternate links are generated from hreflang_ru
and hreflang_uk using ru-UA and uk-UA language codes.

For every new or substantially updated article, verify:

- inclusion of both localized URLs;
- correct lastmod values;
- reciprocal hreflang links;
- consistency with canonical URLs;
- exclusion of service URLs.

Do not modify sitemap.xml manually.

Do not update dates merely to simulate content freshness.

Verify the current sitemap generation logic before changing
these rules.

---

## Sufficiency and stopping rule

The goal is a useful, accurate and complete article,
not endless optimization.

Once a result meets the requirements and receives user approval:

- preserve the approved result;
- do not initiate cosmetic revisions without concrete benefit;
- distinguish mandatory corrections from optional improvements;
- avoid repeating successful checks unless affected by later changes;
- proceed to the next production stage.

Do not sacrifice factual accuracy, usability or safety for speed.

---

## Completion rule

Do not call an article DONE because:

- the text is written;
- images are generated;
- build succeeds;
- publish succeeds;
- commit succeeds;
- push succeeds.

DONE requires completion of all mandatory checks defined in `ARTICLE_PRODUCTION_REGULATION.md`, including production verification.

---

## Behaviour when uncertain

If a technical or editorial detail is uncertain:

1. inspect the repository;
2. inspect the source;
3. inspect generated output;
4. verify against project documentation;
5. only then propose a change.

Do not invent repository state.

---

## References

Always consult the current project versions of:

- `docs/ARTICLE_PRODUCTION_REGULATION.md`
- `docs/TORTOPEDIA_CONTENT_STYLE_GUIDE.md`
- `docs/TORTOPEDIA_SHOP_ASSORTMENT.md`

These references override this skill if they contain newer or more specific project rules.

---

## Operating mode

Default mode for Tortopedia article work:

**Autonomous by default when tools permit; careful, sequential, repository-driven, visually verified, RU/UA synchronized, no speculative file edits.**
