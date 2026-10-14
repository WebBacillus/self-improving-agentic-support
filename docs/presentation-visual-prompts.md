# Presentation Visual Asset Prompts

This document contains standalone prompts for generating the non-text visual assets used in the proposal presentation. Copy only one prompt block at a time into an image-generation service.

These prompts generate **individual visual assets**, not complete slides. Slide titles, body text, tables, timelines, labels, citations, and page numbers must be added later in the presentation application.

## Shared Visual Direction

Apply these principles to every generated asset:

- Academic technology aesthetic: clear, credible, restrained, and suitable for a university research proposal
- Visual style: polished isometric or softly dimensional editorial illustration with simple geometry
- Primary colors: dark navy, charcoal, blue, and cyan
- Risk or rejected-item accent: muted orange
- Background: transparent when supported; otherwise use a plain very light gray background (`#F5F7FA`)
- No logos, trademarks, watermarks, signatures, or recognizable brand interfaces
- No readable words, random letters, numbers, captions, headings, or text embedded in the image
- No complete slide frame, presentation template, title area, footer, or page number
- No photorealistic people, call-center scenes, or generic business handshakes
- No dense dashboard, app screen, browser window, code screenshot, or fake user interface
- Use clean silhouettes and abstract symbols so the final slide text can explain the meaning
- Keep the edges visually clean so the asset can be cropped or placed on a slide without looking like a screenshot

## Visual Asset Map

| Asset ID | Slide | Purpose | Generate as image? | Recommended format |
| :--- | :--- | :--- | :---: | :--- |
| V01 | Cover | Introduce support conversation, official knowledge, and shared memory | Yes | Landscape hero with left-side negative space |
| V02 | Slide 1 | Show the same diagnostic mistake recurring across differently worded cases | Yes | Portrait or square illustration for the right half |
| N01 | Slide 2 | In-scope and out-of-scope boundary | No | Build as editable shapes and labels |
| N03 | Slide 3 | Intended-user table and stakeholder relationships | No | Build as editable table and map |
| V03 | Slide 4 | Show research streams converging on an unresolved gap | Optional | Wide abstract concept illustration |
| V04 | Slide 5 | Autonomous feedback-loop architecture | No | Build as an editable slide diagram |
| N02 | Slide 6 | Official evidence, scenario cards, two-agent generation, and frozen cases | No | Build as an editable data pipeline |
| V05 | Slide 7 | Static versus self-improving three-batch experiment | No | Build as editable lanes and timeline |
| V06 | Slide 8 | Show validated memory entering the system while unsupported memory is rejected | Yes | Portrait or square cutout |
| V07 | Slide 9 | Six-week work plan | No | Build as an editable Gantt chart |

---

## V01 — Cover Hero Visual

### Use on slide

**Cover slide**. Place the image on the right 40–45% of the slide. Put the project title and student information on the left.

### Intended meaning

A customer-support conversation draws evidence from an official knowledge source and contributes a verified lesson to a shared external memory. The image should introduce the topic without attempting to explain the full architecture.

### Copy-paste image prompt

```text
Use case: stylized-concept
Asset type: individual hero illustration for the cover of an academic presentation, not a complete slide
Primary request: create a refined conceptual illustration of an AI customer-support system connecting a conversation, an official knowledge source, and a shared external memory
Scene/backdrop: clean abstract technical space with no room, office, website, or interface background
Subject: on the right side, show a small cluster of two abstract conversation bubbles feeding into a neat stack of official document pages, then connecting to a glowing but restrained shared-memory object made of layered translucent nodes; include a subtle generic indoor security-camera silhouette as a secondary domain cue, with no logo and no product detail
Style/medium: polished isometric editorial illustration, softly dimensional, simple geometry, academic technology aesthetic, credible rather than futuristic
Composition/framing: landscape composition; keep the entire left 50 percent calm and visually empty for a long presentation title; concentrate all meaningful objects on the right; keep the outer edges clean for cropping
Lighting/mood: soft controlled lighting, thoughtful and analytical, no dramatic neon glow
Color palette: dark navy and charcoal structure, blue and cyan connections, very small muted orange accent only if needed
Text: none
Constraints: generate only the illustration asset; no slide layout, no title area, no labels, no captions, no logo, no watermark; represent external memory as a separate knowledge object rather than a human brain; do not depict model training or a humanoid robot
Avoid: readable text, random letters, presentation frame, dashboard, browser window, code, circuit-board background, stock-photo people, customer-service headset, large brand-like security camera, fantasy imagery, excessive glow, visual clutter
```

### Output preference

- Preferred canvas: landscape, approximately **3:2**
- Preferred background: transparent
- Safe crop: retain all important objects within the right 45% of the composition

---

## V02 — Repeated Diagnostic Error

### Use on slide

**Slide 1 — Repeated Diagnostic Errors in Static RAG**. Place the image on the right 40–45% of the slide. Place the problem statements on the left.

### Intended meaning

Two customers describe related smart-camera problems using different wording. A static RAG system treats them as isolated cases and produces the same wrong diagnosis because it retains no evaluated experience from the first case.

### Copy-paste image prompt

```text
Use case: stylized-concept
Asset type: standalone conceptual illustration for the right side of an academic presentation slide, not a complete slide
Primary request: visualize the same diagnostic mistake recurring across two differently worded smart-camera support cases because the AI system has no retained experience memory
Scene/backdrop: clean neutral background with two vertically separated case moments, no interface frame
Subject: show two distinct clusters of abstract customer conversation bubbles, one above and one below, each linked to a small generic indoor security-camera silhouette; make the bubble shapes visibly different to suggest different wording; both case clusters pass through the same static document-retrieval symbol and terminate at the same muted orange wrong-diagnosis symbol; between the first and second case, show a clearly empty or disconnected memory vessel with a broken blue connection, indicating that no lesson was retained
Style/medium: polished isometric editorial illustration, softly dimensional, simple geometry, precise academic technology visual
Composition/framing: portrait or square composition designed for the right half of a 16:9 slide; create a clear top-to-bottom sequence without labels; keep generous spacing between the two cases and make the repeated outcome visually obvious
Lighting/mood: neutral analytical mood, clean and calm, no dramatic effects
Color palette: gray and navy for the static system, blue for information flow, muted orange for the repeated wrong outcome
Text: none
Constraints: generate only the visual asset; show two different case inputs and one repeated incorrect outcome; keep the memory element visibly empty or disconnected; generic camera only, no brand identity; no human faces are necessary
Avoid: readable words, letters, numbers, speech-bubble text, slide title, footer, presentation frame, dashboard, app screenshot, arrows containing text, red emergency symbols, medical imagery, humanoid robot, brain icon, call-center operator, photorealistic office scene, excessive detail
```

### Output preference

- Preferred canvas: **4:5 portrait** or square
- Preferred background: transparent
- Important crop instruction: do not crop the top case, bottom case, empty-memory object, or repeated error symbol

---

## V03 — Research Streams Converging on the Gap

### Use on slide

**Optional asset for Slide 4 — Research Foundations and Remaining Gap**. Use only if the slide-generation service cannot create a clean native convergence graphic. If the slide already contains an editable three-stream structure and the research questions, omit this image to avoid clutter.

### Intended meaning

Three related research streams provide useful components, but a visible unresolved center remains: autonomous, evidence-grounded, cross-case diagnostic learning.

### Copy-paste image prompt

```text
Use case: stylized-concept
Asset type: standalone abstract research-synthesis illustration for an academic presentation, not a complete slide or infographic with text
Primary request: create a clean abstract visual of three distinct research streams converging toward one unresolved central gap
Scene/backdrop: minimal light background with no interface frame
Subject: three visually distinct but stylistically consistent pathways approach the center from the left; the first pathway uses document and magnifying-glass forms to represent retrieval, the second uses layered memory nodes to represent experiential memory, and the third uses a shield and check form to represent evaluation and grounded correction; the three paths nearly connect around a small open central space, making the unresolved gap visible without words
Style/medium: flat-to-softly-dimensional editorial illustration, refined academic diagram aesthetic, minimal geometry
Composition/framing: wide horizontal composition; keep the right side slightly calmer so research questions can be placed nearby in the slide; maintain strong separation among the three pathways
Lighting/mood: clear, analytical, restrained
Color palette: dark navy and charcoal, three related shades of blue and cyan, a small muted orange accent around the unresolved center
Text: none
Constraints: generate only the abstract asset; make the central gap visually clear; no paper titles, author names, labels, slide frame, or decorative background pattern
Avoid: readable text, random symbols, full infographic, flowchart labels, presentation mockup, UI cards, photorealistic books, university seal, humanoid robot, brain icon, overly futuristic circuitry
```

### Output preference

- Preferred canvas: wide landscape, approximately **2:1**
- Preferred background: transparent
- Use sparingly: the research questions must remain the most readable content on the slide

---

## V06 — Memory Validation and Quarantine

### Use on slide

**Slide 8 — Success Measures and Safety Controls**. Place the image beside the metric table only if enough space remains. It may replace decorative icons, but it must not replace the written safety controls.

### Intended meaning

Evidence-grounded memory candidates pass through validation and enter the shared memory, while an unsupported candidate is automatically rejected and isolated.

### Copy-paste image prompt

```text
Use case: stylized-concept
Asset type: standalone validation illustration for the right side of an academic presentation slide, not a complete slide
Primary request: visualize automatic validation protecting a shared experience-memory system from unsupported information
Scene/backdrop: minimal neutral technical space with no software interface
Subject: show several small blue knowledge blocks approaching a transparent validation gate shaped like a precise filter or shield; the accepted blocks contain subtle document-line textures and continue into an organized shared-memory structure made of layered nodes; one inconsistent muted-orange block is diverted into a separate closed quarantine container; keep the official-document source visually upstream from the memory structure
Style/medium: polished isometric editorial illustration, softly dimensional, minimal and precise, academic technology aesthetic
Composition/framing: portrait or square composition for placement beside a table; create one clear accepted path and one clearly separated quarantine path; keep generous empty space around the objects
Lighting/mood: controlled, trustworthy, analytical, no dramatic cybersecurity atmosphere
Color palette: navy and charcoal structure, blue and cyan accepted path, muted orange rejected candidate
Text: none
Constraints: generate only the illustration asset; validation should look procedural and evidence-based rather than magical; quarantine must remain separate from accepted memory; no padlock-heavy cybersecurity cliché; no human reviewer or approval button
Avoid: readable text, checklists with letters, slide frame, dashboard, code screen, warning text, glowing hacker imagery, humanoid robot, brain icon, human hand pressing approve, call-center scene, excessive visual complexity
```

### Output preference

- Preferred canvas: **4:5 portrait** or square
- Preferred background: transparent
- Preserve the separation between the accepted memory and quarantined item when cropping

---

## Visuals That Must Remain Native Slide Objects

Do not send the following descriptions to an image-generation service. They contain labels, experimental logic, or scheduling information that must remain readable and editable.

### Slide 2 — Project Scope and Boundaries

Build the In Scope and Out of Scope boundary as editable native objects. Keep the controlled experiment inside the boundary and live users, production actions, business claims, and additional model experiments outside.

### Slide 3 — Intended Users and Stakeholders

Build the intended-user table and stakeholder relationship map as editable native objects. The slide must distinguish research-output users, direct project roles, potential future beneficiaries, and end customers who do not participate in the experiment.

### Slide 4 — Literature Synthesis and Research Questions

Build the three research streams, research gap, citations, and RQ1/RQ2 as native text and simple slide shapes. V03 may appear only as a small supporting illustration.

### Slide 5 — Autonomous Feedback Loop

Build the architecture as an editable process diagram. It must preserve these exact labeled stages and branches:

1. Support Case
2. Official KB + Experience Retrieval
3. Structured Diagnosis
4. Deterministic Scoring + RAGAS
5. Automatic Feedback Router
6. Retrieval Gap → Grounded Query Variations
7. Reasoning Failure → Corrective Instruction
8. Invalid or Unsupported → Quarantine
9. Automatic Memory Validator
10. Collective Experience Memory for Later Cases

The diagram must also show the separation between the immutable official KB and mutable experience memory. A generated illustration cannot replace this diagram.

### Slide 6 — Required Data and Evidence Pipeline

Build the official-documentation-to-frozen-case pipeline as editable native objects. Keep official evidence, researcher-defined scenario fields, the two isolated AI roles, validation, and the frozen dataset visually distinct. Do not generate this pipeline as a raster image because the provenance labels must remain exact.

### Slide 7 — Experimental Comparison and Timeline

Build the Static RAG and Self-Improving RAG conditions as editable parallel lanes. Show the three batches and memory updates using native objects. The audience must see that only the self-improving lane receives updates.

### Slide 8 — Metric Table

Build the metric names, targets, helped/harmed/unchanged analysis, and responsible-AI controls as editable text and a native table. V06 serves only as supporting art.

### Slide 9 — Gantt Chart

Build the six-week work plan as an editable native Gantt chart. Do not generate it as an image because week labels, work packages, overlaps, and milestones must remain exact and readable.

## Asset Integration Checklist

After generating and inserting each visual:

- Verify that the image contains no accidental letters, numbers, fake labels, logos, or watermark.
- Crop the asset without removing a required subject or breaking its visual sequence.
- Do not place body text over a visually busy area.
- Keep one consistent illustration style and palette across V01, V02, V03, and V06.
- Use each visual only on its assigned slide.
- Preserve enough contrast between slide text and the illustration.
- If an optional illustration makes a slide feel crowded, remove it rather than shrinking the required text.
- Keep all research questions, architecture labels, experimental conditions, metrics, targets, and work-plan details as editable slide content.
