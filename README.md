# Purva's Design Studio

# Master Prompt for Lovable — Purva Agrawal UI/UX Portfolio

---

Build me a one-page personal portfolio website for a Junior UI/UX Designer. Use React + Tailwind CSS. Fully responsive (mobile, tablet, desktop), smooth scroll-triggered fade/slide-in animations on section entry, subtle hover micro-interactions on buttons and cards, and visible keyboard focus states for accessibility.

## Design direction (match this style)
Model the visual style after modern UX-designer portfolio templates like "Julia-X" on Framer: bold, oversized display typography for the hero and section headlines; a confident but minimal color palette (mostly neutral background — off-white or near-black — with one accent color used sparingly for CTAs and highlights); generous whitespace; a stats strip near the hero (years of experience / projects completed / clients or teams worked with); a masonry-style, visually rich project grid; clean pill-style navigation; and a direct, high-contrast "Hire Me" style call-to-action button in the header.

- **Typography:** A bold, characterful sans-serif for headlines (e.g. a geometric or grotesk display face), paired with a clean, highly readable sans-serif for body copy. Set a clear type scale — hero headline should dominate the fold.
- **Color palette:** Pick 4–6 named hex values yourself — a neutral base (off-white or near-black), a near-black/near-white text color, and one confident accent color (not the generic terracotta/orange or generic violet-gradient AI look). Ground the accent in the skincare/beauty-tech case study content below (e.g. a clean teal, coral, or indigo) rather than defaulting to a template color.
- **Layout signature:** Give the page one memorable structural device — for example, numbered case-study chapters, or a sticky side-progress indicator as the user scrolls through the case study — something that reflects that this is a structured, research-backed design process, not just a picture gallery.

## Site structure (single scrolling page, sticky nav)

**1. Navigation (sticky, pill-shaped or minimal underline style)**
Logo/wordmark: "Purva Agrawal" — Links: Work, About, Experience, Contact — CTA button top-right: "Let's Talk" (mailto or scroll-to-contact)

**2. Hero section**
- Eyebrow label: "Junior UI/UX Designer"
- Headline (bold, large): something like "Designing interfaces people don't have to think about."
- Subtext: "I'm Purva — a UI/UX designer crafting high-fidelity, research-backed interfaces in Figma, from wireframe to production-ready handoff."
- Primary CTA: "View My Work" (scrolls to case study) — Secondary CTA: "Download Resume"
- Stats strip (3 stats): "6 Mo. — Design Internship Experience" · "1 — End-to-end Case Study Shipped" · "100% — Design Fidelity on Dev Handoff"

**3. About**
Short bio (rewrite naturally, don't just paste): Creative Junior UI/UX Designer with a strong foundation in typography, visual hierarchy, and component-based design systems. Experienced in creating high-fidelity mockups, responsive layouts, and production-ready assets in Figma. Passionate about crafting visually engaging interfaces that balance brand aesthetics with accessibility and usability best practices. Based in Dhule, Maharashtra, India.

**4. Skills** (group into cards/columns by domain — do not use progress bars or percentages)
- **Design:** Wireframing & Prototyping, High-Fidelity UI Design, Responsive Web & Mobile Design, Design Systems & Component Libraries, Typography & Visual Hierarchy
- **Research:** User Interviews, Usability Testing, User Personas, User Journey Mapping, Information Architecture & Site Maps
- **Tools:** Figma, FigJam
- **Process:** Auto-Layout & Variants, Design Tokens, Developer Handoff & Style Guides

*(Note to self when building: these are placeholder groupings inferred from the work-experience bullets since the resume's skills section wasn't filled in — keep them editable/obvious to swap.)*

**5. Experience**
UI/UX Design Intern — Engineer Sahab Education (6 Months)
- Designed responsive web and mobile interfaces for educational portals and internal tools, translating requirements into low-to-high fidelity wireframes and interactive Figma prototypes
- Built and maintained a reusable Figma component library using Auto-Layout, Variants, and Design Tokens, cutting screen design turnaround time by 20–30%
- Conducted 8–10 user interviews and usability testing sessions with students and faculty, restructuring user flows to improve task completion
- Created site maps, personas, and journey maps to streamline navigation and onboarding
- Prepared design specs, asset exports, and style guides for engineering handoff, ensuring 100% design fidelity

**6. Featured Case Study — "Aqualogica × KwikPass: Registration & Shopping Experience"**
Intro line: A UX audit and redesign of Aqualogica's (a Honasa Consumer brand) registration flow and e-commerce shopping experience, applying core UX laws to simplify decisions and sharpen visual hierarchy.

Present as 4 chapters/screens in the masonry or stepped case-study grid, each with: screen name, a one-line "what this screen does," then the two lines below verbatim:

**Chapter 1 — Registration**
*UX Laws Applied:* Used Hick's Law, Law of Proximity, Visual Hierarchy, Jakob's Law, and Von Restorff Effect to simplify the form, organize content, and highlight the Submit action.
*Impact:* Improved clarity, usability, and focus, making registration faster and easier to complete.

**Chapter 2 — Homepage / Best Sellers**
*UX Laws Applied:* Used Hick's Law, Law of Proximity, Visual Hierarchy, Jakob's Law, and Von Restorff Effect to organize product details, improve scanning, and highlight key actions.
*Impact:* Made product cards clearer, easier to compare, and faster to browse.

**Chapter 3 — Search & Discovery**
*UX Laws Applied:* Used Fitts's Law, Hick's Law, Law of Proximity, Jakob's Law, and Von Restorff Effect to make search easy to access, organize suggestions clearly, and highlight popular searches.
*Impact:* Made product discovery faster, search more intuitive, and navigation easier for users.

**Chapter 4 — Product Detail Page**
*UX Laws Applied:* Used Fitts's Law, Hick's Law, Law of Proximity, Visual Hierarchy, and Von Restorff Effect to make the Add to Cart button easy to reach, simplify size selection, and group price, offers, and product details logically.
*Impact:* Made the buying decision faster, product information easier to scan, and the key action impossible to miss.

Use image placeholders (labeled `screen-1-registration.png`, `screen-2-homepage.png`, `screen-3-search.png`, `screen-4-pdp.png`) sized for mobile-app-style screenshots (portrait, rounded corners, subtle shadow/browser-frame) so real screenshots can be dropped in later.

**7. Education**
- Master of Computer Applications (MCA) — SVKM's Institute of Technology, Dhule (09/2024 – 07/2026)
- Bachelor of Computer Application (BCA) — WKBSM Women's College, Dhule (07/2020 – 04/2023) — CGPA 8.01/10

**8. Contact / Footer**
Headline: "Let's build something people enjoy using."
CTA button: "Email Me" → mailto:purvaagrawal48@gmail.com
Details: Dhule, Maharashtra, India · +91 7020521085 · purvaagrawal48@gmail.com
Optional: LinkedIn / Behance icon links (leave as placeholder hrefs "#")

## Technical requirements
- Semantic HTML, accessible color contrast, visible focus rings on all interactive elements
- Respect `prefers-reduced-motion`
- All copy above should read as natural, confident, beginner-to-mid-level portfolio copy — not corporate or stiff
- Keep the whole page cohesive: one accent color used consistently for all CTAs, links, and highlight badges across every section

This project was built with [Lovable](https://lovable.dev).

## Build with Lovable

Continue developing this project in the [Lovable editor](https://lovable.dev/projects/ce50bd1f-1e2c-409d-a781-7ab93e3af172).

- **Ship faster**: describe what you want to build and Lovable handles the code.
- **Stay in sync**: every change made in Lovable is committed straight to this repository.
- **Full ownership**: this code is yours. Push to `main` on GitHub and your changes sync back into Lovable, ready for your next prompt.

## Development

Prefer working locally? You need Node.js and npm — [install with nvm](https://github.com/nvm-sh/nvm#installing-and-updating).

```sh
git clone <this-repository-url>
cd <repository-name>
npm i
npm run dev
```
