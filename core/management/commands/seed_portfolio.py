"""Fills an empty database with Purva's content. Facts come from her resume; nothing is invented.

Safe to run on every deploy: it stops if a profile already exists, so admin edits are never overwritten.
"""
from pathlib import Path

from django.core.files import File
from django.core.management.base import BaseCommand
from django.db import transaction

from core import models as m

SEED_DIR = Path(__file__).resolve().parents[2] / "seed"

SECTION_PROMPTS = [
    ("Research", "text", "DRAFT: What did you research, with whom, and how? Link or summarise real notes only."),
    ("Who it is for", "text", "DRAFT: Describe the target users you designed for."),
    ("User flow", "flow", "DRAFT: One step per line in the points box, or attach your real flow as an image."),
    ("Wireframes", "gallery", "DRAFT: Attach real wireframes from Figma."),
    ("Final screens", "gallery", "DRAFT: Attach real high-fidelity screens from Figma."),
    ("Testing and changes", "text", "DRAFT: Only if you tested it. What did people struggle with and what changed?"),
    ("What I learned", "text", "DRAFT: Two or three honest reflections."),
]


class Command(BaseCommand):
    help = "Load the starting content into an empty database."

    def add_arguments(self, parser):
        parser.add_argument("--refresh-projects", action="store_true",
                            help="Replace all projects, categories and the resume PDF with the supplied versions. "
                                 "Your profile, experience and messages stay as they are.")

    @transaction.atomic
    def handle(self, *args, **options):
        if options["refresh_projects"]:
            m.Project.objects.all().delete()
            m.Category.objects.all().delete()
            self.projects()
            self.resume_pdf()
            self.stdout.write(self.style.SUCCESS("Projects refreshed."))
            return
        if m.Profile.objects.exists():
            self.stdout.write("Content already exists, nothing changed.")
            return
        self.profile()
        self.resume_facts()
        self.projects()
        self.resume_pdf()
        self.stdout.write(self.style.SUCCESS("Portfolio content loaded."))

    def resume_pdf(self):
        with (SEED_DIR / "Purva_Agrawal_UIUX_Resume.pdf").open("rb") as handle:
            m.Resume.objects.create(file=File(handle, name="Purva_Agrawal_UIUX_Resume.pdf"))

    def profile(self):
        m.Profile.objects.create(
            name="Purva Agrawal", role="UI/UX Designer", location="Indore, Madhya Pradesh",
            email="purvaagrawal48@gmail.com", phone="7020521085",
            headline="UI/UX designer turning complicated tasks into clear screens.",
            intro="I’m Purva Agrawal. I design web and mobile products in Figma, from the first user flow to the finished interface.",
            summary="UI/UX Designer with an MCA background and hands-on industry internship and freelance experience. "
                    "Skilled in translating business requirements into intuitive user flows, responsive interfaces and "
                    "reusable Figma components, with a focus on usability and design consistency.",
            about_lead="I studied how software is built. Now I design how it feels to use.",
            about_body="My background is in computer applications, first a bachelor’s and then a master’s degree. "
                       "It taught me to think in systems: what a product has to do, what it depends on and where it can go wrong.\n\n"
                       "UI/UX design lets me start from the other side, with the person looking at the screen. "
                       "I trained in it through a UI/UX Design with AI course and a Figma course, and practised by redesigning "
                       "and imagining products of my own.\n\n"
                       "Today I’m a UI/UX design intern at Infograins, working on a lender mobile application, and I take on "
                       "freelance interface projects. My technical background helps when I work with developers, "
                       "because I can talk about states, data and edge cases as well as layout.",
            philosophy="Start with the decision: Every screen asks someone to decide something. I find that decision first and arrange the rest around it.\n"
                       "Order before decoration: Grouping, spacing and type size do most of the work. Colour comes after.\n"
                       "Build it once, reuse it well: Components and variants keep a product consistent as it grows, and make handover easier.",
            availability="Open to UI/UX Designer, Junior Product Designer and design internship roles.",
            work_note="I also design a lender mobile application at Infograins. That is company work, so it isn’t shown here.",
            seo_description="Portfolio of Purva Agrawal, a UI/UX designer in Indore, India. Case studies in shopping, "
                            "e-commerce, education and home maintenance products.")
        for i, (label, url, text) in enumerate([
            ("LinkedIn", "https://www.linkedin.com/in/purva-agrawalll", "Work history and updates"),
            ("Behance", "https://www.behance.net/purvaagrawal3", "Full project presentations"),
        ]):
            m.SocialLink.objects.create(label=label, url=url, description=text, order=i)
        for i, (title, text) in enumerate([
            ("Map the flow", "I turn the requirement into a user flow: who arrives, what they need and each step until they are done."),
            ("Set the structure", "I decide what belongs on each screen and in what order, then lay it out in wireframes."),
            ("Build the components", "Buttons, cards and inputs become Figma components with variants and Auto Layout, so screens stay consistent."),
            ("Finish the interface", "I design responsive, high-fidelity screens, link them into a prototype and refine details with developers."),
        ]):
            m.ProcessStep.objects.create(title=title, text=text, order=i)

    def resume_facts(self):
        m.Experience.objects.create(
            title="UI/UX Design Intern", organisation="Infograins", dates="Nov 2026 – Present", order=0, bullets=(
                "Translate business requirements into intuitive user flows and responsive web and mobile interfaces.\n"
                "Create high-fidelity designs and reusable Figma components, collaborating with developers to refine product workflows.\n"
                "Design a lender mobile application covering financial institution onboarding, borrower management and loan management."))
        freelance = m.Experience.objects.create(
            title="Freelance UI/UX Designer", organisation="Self-Employed", dates="Oct 2026 – Present", order=1,
            bullets="Turn client requirements into user flows, wireframes and responsive web application designs.")
        m.Experience.objects.create(
            parent=freelance, title="ChronoCampus — College Timetable Management System", dates="Dec 2026 – Present", order=0,
            bullets="Designing role-based dashboards for administrators, faculty and students, simplifying timetable "
                    "management, faculty availability and lecture rescheduling workflows.")
        m.Experience.objects.create(
            parent=freelance, title="CrimeSketch ID — AI-Based Facial Sketch Matching System", dates="Oct 2026 – Dec 2026", order=1,
            bullets="Designed interfaces for facial sketch uploads, live webcam matching and search results, focusing on "
                    "intuitive navigation and clear visual hierarchy.")
        m.Education.objects.create(qualification="Master of Computer Applications (MCA)", order=0,
                                   institution="SVKM’s Institute of Technology, Dhule", dates="2024 – 2026")
        m.Education.objects.create(qualification="Bachelor of Computer Applications (BCA)", order=1,
                                   institution="WKBSM Women College, Dhule", dates="2021 – 2024")
        m.Certification.objects.create(name="UI/UX Design with AI", issuer="Engineer Sahab Education",
                                       dates="May 2026 – Jul 2026", order=0)
        m.Certification.objects.create(name="Figma UI UX Design Essentials", issuer="Udemy", dates="Mar 2026", order=1,
                                       url="https://www.udemy.com/certificate/UC-08e347b6-8dba-4da4-ae32-1198514b08a3/")
        groups = [
            ("UX Design", "Working out what people need to do and the shortest honest path to it.",
             ["User Flows", "Information Architecture", "User Journey Mapping", "Competitive Analysis"]),
            ("UI Design", "Making the important thing obvious on every screen size.",
             ["Wireframing", "High-Fidelity Design", "Responsive Design", "Visual Hierarchy", "Interaction Design",
              "Interactive Prototyping"]),
            ("Design Systems", "Reusable parts that keep a product consistent.", ["Components", "Variants", "Auto Layout"]),
            ("Tools & Technologies", "What I work in day to day.",
             ["Figma", "FigJam", "AI-Assisted Design", "HTML/CSS (Basic)"]),
        ]
        for i, (name, text, skills) in enumerate(groups):
            group = m.SkillGroup.objects.create(name=name, description=text, order=i)
            m.Skill.objects.bulk_create(m.Skill(group=group, name=s, order=n) for n, s in enumerate(skills))

    def projects(self):
        cats = {slug: m.Category.objects.create(name=name, slug=slug, order=i) for i, (slug, name) in enumerate([
            ("product-design", "Product Design"), ("website-design", "Website Design"),
            ("mobile-app-design", "Mobile App Design"), ("client-projects", "Client Projects")])}

        def picture(name):
            return File((SEED_DIR / "media" / f"{name}.webp").open("rb"), name=f"{name}.webp")

        def add(categories, sections=(), drafts=False, cover=None, **fields):
            """Each section is (title, kind, body, points, images); each image is a dict of ProjectMedia fields."""
            if cover:
                fields["cover"] = picture(cover)
            project = m.Project.objects.create(**fields)
            project.categories.set(cats[c] for c in categories)
            for i, (title, kind, body, points, images) in enumerate(sections):
                section = m.CaseSection.objects.create(project=project, title=title, kind=kind, body=body,
                                                       points=points, order=i * 10, published=True)
                for n, image in enumerate(images):
                    m.ProjectMedia.objects.create(project=project, section=section, order=n,
                                                  **{**image, "image": picture(image["image"])})
            if drafts:
                for i, (title, kind, body) in enumerate(SECTION_PROMPTS):
                    m.CaseSection.objects.create(project=project, title=title, kind=kind, body=body, order=200 + i * 10)
            return project

        live = m.Project.Status.PUBLISHED
        add(["product-design", "mobile-app-design"], [
            ("The problem", "text",
             "Online shoppers struggle to understand and compare product information. They hesitate, abandon the purchase, or buy "
             "something that has to go back.\n\n"
             "It is a costly gap. A 2026 study by GS1 India and Kanvic Consulting estimates that poor product data costs India’s "
             "e-commerce and quick-commerce sector about ₹5,000 crore in revenue a year.", "", []),
            ("What I set out to do", "points", "",
             "Simplify specifications: Make product details readable without technical knowledge.\n"
             "Show what is missing: Tell shoppers when information has not been provided, instead of hiding the gap.\n"
             "Make comparison easy: Let people weigh two products without switching between pages.\n"
             "Support a confident decision: Help shoppers check fit, quality and suitability before they pay.", []),
            ("Looking at the competition", "table",
             "I compared ten features across Amazon, Flipkart and Meesho. None of the three checked whether product information was "
             "consistent, or scored how complete it was. That gap became the centre of TruePick.",
             "Feature | Amazon | Flipkart | Meesho\nSize recommendation | Yes | No | No\nSize measurements | Yes | Yes | Yes\n"
             "Structured product specifications | Yes | Yes | Partial\nMaterial and fabric information | Yes | Yes | Partial\n"
             "Review insights and sentiment | Yes | Yes | Limited\nCustomer photos and videos | Yes | Yes | Yes\n"
             "AI or decision assistance | Yes | No | No\nProduct comparison support | Yes | No | No\n"
             "Information consistency check | No | No | No\nInformation completeness score | No | No | No", []),
            ("Who it is for", "points", "Two personas kept the decisions grounded.",
             "Diya, 20, student: Wants relevant details quickly. Key information is hard to find, technical terms get in the way, "
             "and similar products mean switching between pages.\n"
             "Raj, 25, corporate employee: Wants to know what to expect before buying. Photos create unrealistic expectations, and "
             "incomplete details lead to unsuitable purchases and returns.", []),
            ("Structure and flow", "gallery",
             "Four areas hold the app together: home, search, compare and profile. Size help and the pre-purchase check sit beside the "
             "main path, so people who need them find them and everyone else keeps moving.", "", [
                 {"image": "truepick-architecture", "alt": "Information architecture with home, search, compare products and profile, "
                  "and the screens under each", "caption": "Information architecture"},
                 {"image": "truepick-flow", "alt": "User flow from opening the app to a purchase decision, with decision points for "
                  "login, size help and readiness to buy", "caption": "User flow"}]),
            ("Wireframes", "gallery",
             "I worked in greyscale first, to settle the content hierarchy before any colour. The confidence score, the missing "
             "details and the size check were already the most visible things on the page.", "", [
                 {"image": "truepick-wireframes", "alt": "Three mid-fidelity wireframes: product page, full product information and "
                  "size measurements", "caption": "Mid-fidelity wireframes: product page, product information and size finder"}]),
            ("Key design decisions", "features", "", "", [
                {"image": "truepick-meter", "frame": "phone", "title": "A score that admits what it doesn’t know",
                 "alt": "TruePick product page showing Purchase Confidence at 82 percent",
                 "text": "The Product Confidence Meter, shown in the app as Purchase Confidence, sits right below the product overview. "
                         "It measures how much essential information is available.\n\nThe screen says plainly that the score is not about "
                         "product quality, and one tap shows what is missing."},
                {"image": "truepick-sizing", "frame": "phone", "title": "Three ways to find a size",
                 "alt": "TruePick size finder with height, weight, usual size and photo upload",
                 "text": "Shoppers can check garment measurements in inches or centimetres, enter their height and weight, or upload a "
                         "photo. Their usual size is optional, so nobody is blocked by a question they can’t answer."},
                {"image": "truepick-details", "frame": "phone", "title": "Specifications in the same order, every time",
                 "alt": "TruePick product information grouped into six numbered sections",
                 "text": "Material, fit and sleeve are visible at a glance. Everything else opens from six numbered sections, from "
                         "essential details to what’s included, so people don’t have to dig through small print."},
                {"image": "truepick-compare", "frame": "phone", "title": "A comparison that doesn’t pick a winner",
                 "alt": "TruePick comparing two T-shirts side by side with completeness scores of 82 and 94 percent",
                 "text": "Two products sit side by side with price, material, fit and completeness, followed by a ten-attribute "
                         "specification matrix. The insight explains the difference and leaves the choice to the shopper."},
                {"image": "truepick-checklist", "frame": "plain", "title": "A pause before paying",
                 "alt": "TruePick readiness checklist with four optional checks and a Ready to Buy button",
                 "text": "Before checkout, a short checklist covers size, material, measurements and missing information. It is optional, "
                         "and the screen says so. The aim is to help people reflect, not to slow them down."}]),
            ("Visual system", "palette", "Roboto Flex keeps small product details readable. Deep plum marks the main actions, and saffron "
             "is kept for highlights and indicators.",
             "#583C55 Deep Plum: Primary buttons, logo, active states\n#C28B42 Muted Saffron: Highlights, badges, indicators\n"
             "#29272B Graphite: Headings and body text\n#E9E1E9 Mist Lilac: Comparison panels, selected filters\n"
             "#F9F3EA Soft Cream: App background\n#F5F2F4 Soft Lavender White: App screens", []),
            ("Component library", "gallery", "Buttons, navigation and information panels were built with their states, so every screen "
             "draws from the same parts.", "", [
                 {"image": "truepick-components", "alt": "TruePick component library with category icons, navigation states, buttons "
                  "and an expandable details panel", "caption": "Category icons, navigation states, buttons and detail panels"}]),
            ("Where it ended up", "text",
             "TruePick brings product information, size help and comparison into one place, and is honest about the gaps. It aims to "
             "reduce purchase uncertainty and avoidable returns.\n\n"
             "It is a concept, so those effects have not been measured. The next step would be to test with real shoppers whether the "
             "confidence score is read as completeness, and not as quality.", "", []),
        ], cover="truepick-cover", title="TruePick", subtitle="Smart Shopping Platform", slug="truepick", status=live, featured=True,
            order=0, tint="#E9E1E9", ink="#583C55",
            headline="A shopping app that is honest about what you don’t know yet.",
            summary="A mobile shopping concept that tackles purchase uncertainty through a Product Confidence Meter, structured "
                    "specifications, product comparison and AI-powered review summaries.",
            project_type="Independent Concept Project", role="Solo UI/UX designer", date_label="Oct 2026", duration="4 weeks",
            tools="Figma", cover_art="meter", external_label="See it on Behance",
            cover_alt="Four TruePick screens on a plum background: product details, confidence score, comparison and size finder",
            external_url="https://www.behance.net/gallery/257222757/TruePick-Smart-Shopping-Platform",
            show_on_resume=True, resume_order=1, resume_text="Designed a shopping experience addressing purchase uncertainty through a "
            "Product Confidence Meter, structured specifications, product comparison and AI-powered review summaries.",
            seo_description="Case study: TruePick, a shopping app concept by Purva Agrawal that shows how complete product information "
                            "is, with size help and side-by-side comparison.")
        add(["website-design"], [
            ("The challenge", "points",
             "I audited the existing store, from registration and product discovery to product pages and checkout. Three kinds of "
             "friction kept coming up.",
             "Competing visual hierarchy: Many elements ask for attention at once, so the important shopping actions are harder to spot.\n"
             "Friction at checkout: Registration, cart and checkout carry distractions that make the path to purchase less focused.\n"
             "Scattered information: Details that help people find and judge a product are spread across the experience.", [
                 {"image": "aqualogica-cards-before", "frame": "desktop", "alt": "Original Best Sellers section with badges, sizes and "
                  "long descriptions competing on each product card", "caption": "The original Best Sellers section. Badges, sizes, "
                  "descriptions and offers compete on every card."}]),
            ("Before and after", "compare", "The redesigned homepage puts search across the full width and brings trending searches onto "
             "the page. Drag to compare.", "", [
                 {"image": "aqualogica-home-before", "alt": "Aqualogica homepage before, with a small search field in the corner"},
                 {"image": "aqualogica-home-after", "alt": "Redesigned homepage with a wide search bar and trending searches"}]),
            ("Key design decisions", "features", "The redesign covers eight touchpoints: registration, checkout, product cards, cart, "
             "search, product page, additional information and promotional content.", "", [
                 {"image": "aqualogica-cards", "frame": "desktop", "title": "Product cards that can be compared at a glance",
                  "alt": "Redesigned Best Sellers with a single row of filters and simplified product cards",
                  "text": "One row of filters replaces the crowded grid. Each card keeps the same order: product, rating, price and one "
                          "clear action.", "principle": "Hick’s law"},
                 {"image": "aqualogica-product", "frame": "desktop", "title": "A product page grouped around the decision",
                  "alt": "Redesigned product page with benefits, price, pack sizes and Add to cart grouped together",
                  "text": "Benefits, price, pack sizes and the main action now sit together. The large AI section became a small Ask AI "
                          "button, there for anyone who needs it. Additional details moved up from below the secondary content.",
                  "principle": "Progressive disclosure"},
                 {"image": "aqualogica-registration", "title": "Registration with one job",
                  "alt": "Redesigned registration panel with three short benefits and a mobile number field",
                  "text": "Three large benefit tiles became three short lines, so the mobile number field and the button are the first "
                          "things people see.", "principle": "Goal-gradient effect"},
                 {"image": "aqualogica-cart", "title": "A cart that shows the products first",
                  "alt": "Redesigned cart listing two products above the available offers",
                  "text": "The original cart opened with offers. Now the products come first and offers follow, which keeps attention on "
                          "finishing the purchase.", "principle": "Goal-gradient effect"},
                 {"image": "aqualogica-payment", "title": "A suggested way to pay",
                  "alt": "Redesigned checkout with offers and a highlighted suggested payment method",
                  "text": "Checkout highlights one suggested payment method and keeps the rest in a simple list below it.",
                  "principle": "Goal-gradient effect"}]),
            ("Smaller changes that add up", "points", "",
             "Search and discovery: The original search relied on people knowing what to look for. A wider bar and visible trending searches "
             "let them recognise it instead.\n"
             "Reasons to love: Tall promotional banners meant a lot of scrolling. They became one horizontal carousel.", []),
            ("Working within the brand", "palette", "The redesign keeps Aqualogica’s identity. Inter carries the interface for legibility, "
             "on a 12-column grid at 1440 px.",
             "#0066CC Brand Blue: Main actions and recognition\n#013365 Navy: Hierarchy and panels\n#000000 Black: Headings and key text\n"
             "#4B5563 Slate: Body and secondary text\n#F4F6F8 Surface: Separation between areas", []),
            ("Where it ended up", "text",
             "I refined the interactions the store already had, and did not try to reinvent them. The result is a clearer, more focused "
             "path from finding a product to paying for it.\n\n"
             "This is a self-initiated redesign, so it has not been tested on the live store.", "", []),
        ], cover="aqualogica-cover", title="Aqualogica", subtitle="E-commerce Experience Redesign", slug="aqualogica", status=live,
            featured=True, order=1, tint="#DCEBFA", ink="#013365",
            headline="Eight touchpoints redesigned so that shopping for skincare takes less effort.",
            summary="An independent redesign of eight e-commerce touchpoints, improving product discovery, information hierarchy, "
                    "product cards and purchasing workflows.",
            project_type="Independent Design Project", role="Solo UI/UX designer", date_label="Sep 2026", duration="4 weeks",
            tools="Figma", disclaimer="Self-initiated redesign. Not commissioned by, or affiliated with, Aqualogica.",
            cover_art="ripple", external_label="See it on Behance",
            cover_alt="Redesigned Aqualogica product page, product cards and cart on a pale blue background",
            external_url="https://www.behance.net/gallery/255164523/Aqualogica-Website-Resdesign",
            show_on_resume=True, resume_order=0, resume_text="Redesigned eight e-commerce touchpoints, improving product discovery, "
            "information hierarchy, product cards and purchasing workflows.",
            seo_description="Case study: an independent redesign of the Aqualogica online store by Purva Agrawal, covering eight "
                            "touchpoints from search to checkout.")
        add(["product-design"], [
            ("The problem", "text",
             "Homework, assignments and exams all compete for a student’s attention, each with its own deadline. "
             "When they are kept apart, the student has to work out what matters today.", "", []),
            ("What the dashboard does", "points", "",
             "Brings work together: Homework, assignments and exams share one responsive dashboard.\n"
             "Puts deadlines first: Work is prioritised by when it is due.\n"
             "Shows what is done: Submission tracking makes the status of each piece of work visible.", []),
            ("Where it stands", "text", "BrightStep is still in progress as a group project. This page will grow as the design does.", "", []),
        ], drafts=True, title="BrightStep", subtitle="Responsive Educational Web App", slug="brightstep", status=live, featured=True,
            order=2, tint="#F8EAD3", ink="#7A4310", headline="One dashboard that tells students what to do next.",
            summary="A responsive web app that organises homework, assignments and exams, with deadline prioritisation and submission tracking.",
            project_type="Group Project", role="UI/UX designer in a group",
            contribution="I am designing the responsive student dashboard for homework, assignments and exams, including deadline "
                         "prioritisation and submission tracking.",
            date_label="Ongoing", tools="Figma", cover_art="steps", show_on_resume=True, resume_order=2,
            resume_text="Designing a responsive student dashboard that organizes homework, assignments and exams with deadline "
                        "prioritization and submission tracking.",
            seo_description="BrightStep is a student dashboard that brings homework, assignments and exams together. "
                            "Group project, design by Purva Agrawal.")
        add(["client-projects", "product-design"], [
            ("The problem", "text",
             "A college timetable connects everyone, and one change affects several people at once. When a lecture moves, "
             "someone has to know which faculty are available and which students need to hear about it.", "", []),
            ("One system, three dashboards", "points", "Each role gets its own dashboard.",
             "Administrators: Manage the timetable.\nFaculty: Availability and lecture rescheduling.\n"
             "Students: Their timetable, including changes to it.", []),
            ("What I am simplifying", "points", "",
             "Timetable management: Building and maintaining the schedule.\nFaculty availability: Knowing who is free, and when.\n"
             "Lecture rescheduling: Moving a lecture without losing track of who it affects.", []),
            ("Where it stands", "text", "The project started in December 2026 and is in progress. Screens aren’t shown here because this is "
             "client work.", "", []),
        ], drafts=True, title="ChronoCampus", subtitle="College Timetable Management System", slug="chronocampus", status=live, order=3,
            tint="#E3E8F5", ink="#2F4A7A", headline="Timetables, availability and rescheduling for a whole college.",
            summary="Role-based dashboards for administrators, faculty and students, simplifying timetable management, faculty "
                    "availability and lecture rescheduling workflows.",
            project_type="Freelance client project", role="Freelance UI/UX designer",
            contribution="I am designing the role-based dashboards and the workflows behind them. Development is outside my role.",
            date_label="Dec 2026 – Present", tools="Figma", cover_art="timetable",
            seo_description="ChronoCampus is a college timetable management system. Role-based dashboards designed by Purva Agrawal, "
                            "freelance UI/UX designer.")
        add(["client-projects", "product-design"], [
            ("The problem", "text",
             "Matching a facial sketch involves uploading an image, waiting for results and judging them carefully. The interface has to "
             "keep each step clear, because the person using it is making a serious judgement.", "", []),
            ("Three parts of the interface", "points", "",
             "Sketch upload: Adding a facial sketch to start a search.\nLive webcam matching: Comparing against a live camera view.\n"
             "Search results: Reviewing possible matches.", []),
            ("What I focused on", "points", "",
             "Intuitive navigation: Moving between upload, live matching and results without getting lost.\n"
             "Clear visual hierarchy: Making the information that supports a judgement stand out from everything else.", []),
            ("About this page", "text", "Screens aren’t shown here because this is client work.", "", []),
        ], drafts=True, title="CrimeSketch ID", subtitle="AI-Based Facial Sketch Matching System", slug="crimesketch-id", status=live,
            order=4, tint="#E6E3E0", ink="#2A2B31", headline="A clear path from a facial sketch to possible matches.",
            summary="Interfaces for facial sketch uploads, live webcam matching and search results, focusing on intuitive navigation "
                    "and clear visual hierarchy.",
            project_type="Freelance client project", role="Freelance UI/UX designer",
            contribution="I designed the interface. I did not build the matching system or its AI.",
            date_label="Oct 2026 – Dec 2026", tools="Figma", cover_art="sketch",
            seo_description="CrimeSketch ID is a facial sketch matching system. Upload, live matching and results interfaces designed by "
                            "Purva Agrawal.")
        add(["product-design"], [
            ("The problem", "text",
             "When something breaks at home, a resident has two jobs: explain the fault, and get someone to come. "
             "Fixora puts both in one web application.", "", []),
            ("What I focused on", "points", "",
             "Complaint reporting: How a resident describes and submits a maintenance problem.\n"
             "Service booking: How a resident arranges the visit.", []),
            ("Working with the team", "text",
             "Fixora went beyond the design file. I worked with my teammates as the interface was implemented and deployed.", "", []),
        ], drafts=True, title="Fixora", subtitle="Residential Maintenance Web Application", slug="fixora", status=live, order=5,
            tint="#E3EADC", ink="#35502F", headline="Reporting a repair and booking the visit, in one place.",
            summary="A web application for residential maintenance, designed around complaint reporting and service booking.",
            project_type="College group project", role="UI/UX designer in a group",
            contribution="I designed the UI/UX in Figma and collaborated with teammates on implementation and deployment.",
            tools="Figma", cover_art="plan", external_url="https://fixora-app.onrender.com/", external_label="Open the live web app",
            seo_description="Fixora is a residential maintenance web app for reporting problems and booking services. "
                            "College group project, UI/UX by Purva Agrawal.")
