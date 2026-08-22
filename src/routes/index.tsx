import { createFileRoute } from "@tanstack/react-router";
import { useEffect, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { ArrowDown, ArrowUpRight, Mail, MapPin, Phone } from "lucide-react";
import { Reveal } from "@/components/Reveal";
import { ScreenPlaceholder } from "@/components/portfolio/ScreenPlaceholder";
import screen1 from "@/assets/Registration.png";
import screen2 from "@/assets/Best Seller.png";
import screen3 from "@/assets/Search Bar.png";
import screen4 from "@/assets/Product Details.png";
import screen5 from "@/assets/Additional Info.png";
import screen6 from "@/assets/Reasons to Love.png";
import screen7 from "@/assets/Cart Drawer.png";
import screen8 from "@/assets/Checkout.png";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "Purva Agrawal — Junior UI/UX Designer Portfolio" },
      {
        name: "description",
        content:
          "Portfolio of Purva Agrawal, a junior UI/UX designer in Pune, India — research-backed Figma interfaces, design systems and a full Aqualogica × KwikPass case study.",
      },
      { property: "og:title", content: "Purva Agrawal — Junior UI/UX Designer" },
      {
        property: "og:description",
        content:
          "Research-backed, high-fidelity interface design in Figma — from wireframe to developer handoff.",
      },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: Index,
});

const NAV = [
  { label: "Work", href: "#work" },
  { label: "About", href: "#about" },
  { label: "Experience", href: "#experience" },
  { label: "Contact", href: "#contact" },
];

const SKILLS = [
  {
    group: "Design",
    items: [
      "Wireframing & Prototyping",
      "High-Fidelity UI Design",
      "Responsive Web & Mobile Design",
      "Design Systems & Component Libraries",
      "Typography & Visual Hierarchy",
    ],
  },
  {
    group: "Research",
    items: [
      "User Interviews",
      "Usability Testing",
      "User Personas",
      "User Journey Mapping",
      "Information Architecture & Site Maps",
    ],
  },
  { group: "Tools", items: ["Figma", "FigJam"] },
  {
    group: "Process",
    items: ["Auto-Layout & Variants", "Design Tokens", "Developer Handoff & Style Guides"],
  },
];

const CHAPTERS = [
  {
    n: "01",
    name: "Registration Screen",
    shortName: "Registration",
    law: "Hick's Law",
    description:
      "A simplified single-input sign-up paired with clear, upfront value propositions minimizes decision time and reduces cognitive load during onboarding.",
    src: screen1,
  },
  {
    n: "02",
    name: "Best Sellers Section",
    shortName: "Best Sellers",
    law: "Hick's Law",
    description:
      "Replacing cluttered, multi-tier product grids with a clean horizontal filter bar and high-contrast cards speeds up browsing and reduces decision fatigue for shoppers.",
    src: screen2,
  },
  {
    n: "03",
    name: "Search & Discovery Overlay",
    shortName: "Search Bar",
    law: "Recognition Rather Than Recall",
    description:
      "Replacing an intrusive, cluttered dropdown overlay with an integrated full-width search experience and visual category shortcuts enables faster recognition over recall, improving product discoverability.",
    src: screen3,
  },
  {
    n: "04",
    name: "Product Details Page (PDP)",
    shortName: "Product Detail",
    law: "Law of Proximity",
    description:
      "Structuring key product USPs into visual metric badges and creating clear spatial grouping between pricing, variants, and CTAs reduces visual friction and accelerates purchasing intent.",
    src: screen4,
  },
  {
    n: "05",
    name: "Product Information Architecture",
    shortName: "Additional Info",
    law: "Progressive Disclosure",
    description:
      "Organizing extensive product details into structured, progressive accordions alongside a sticky action bar allows users to access critical information on demand without overwhelming the page hierarchy.",
    src: screen5,
  },
  {
    n: "06",
    name: "Reasons to Love Section",
    shortName: "Reasons to Love",
    law: "Occam's Razor",
    description:
      "Consolidating repetitive, vertically stacked promotional banners into a unified, high-impact horizontal section removes visual redundancy, prevents scroll fatigue, and highlights key trust badges efficiently.",
    src: screen6,
  },
  {
    n: "07",
    name: "Cart Drawer",
    shortName: "Cart",
    law: "Jakob's Law",
    description:
      "Prioritizing added items above promotional coupon cards aligns with standard e-commerce mental models, ensuring users instantly verify their order before progressing toward checkout.",
    src: screen7,
  },
  {
    n: "08",
    name: "Checkout & Payment Flow",
    shortName: "Checkout",
    law: "Von Restorff Effect",
    description:
      "Highlighting a recommended payment method with visual contrast and an instant discount incentive guides attention to the fastest checkout path, reducing final transaction drop-off.",
    src: screen8,
  },
];

const EXPERIENCE = [
  "Designed responsive web and mobile interfaces for educational portals and internal tools, translating requirements into low-to-high fidelity wireframes and interactive Figma prototypes.",
  "Built and maintained a reusable Figma component library using Auto-Layout, Variants and Design Tokens, cutting screen design turnaround time by 20–30%.",
  "Ran 8–10 user interviews and usability testing sessions with students and faculty, then restructured user flows to improve task completion.",
  "Created site maps, personas and journey maps to streamline navigation and onboarding.",
  "Prepared design specs, asset exports and style guides for engineering handoff, keeping 100% design fidelity.",
];

const EDUCATION = [
  {
    degree: "Master of Computer Applications (MCA)",
    school: "SVKM's Institute of Technology, Dhule",
    period: "09/2024 – 07/2026",
    note: "",
  },
  {
    degree: "Bachelor of Computer Application (BCA)",
    school: "WKBSM Women's College, Dhule",
    period: "07/2020 – 04/2023",
    note: "CGPA 8.01 / 10",
  },
];

function useActiveChapter() {
  const [active, setActive] = useState(0);
  useEffect(() => {
    const nodes = CHAPTERS.map((_, i) => document.getElementById(`chapter-${i + 1}`));
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            const idx = nodes.findIndex((n) => n === e.target);
            if (idx >= 0) setActive(idx);
          }
        });
      },
      { rootMargin: "-45% 0px -45% 0px" },
    );
    nodes.forEach((n) => n && io.observe(n));
    return () => io.disconnect();
  }, []);
  return active;
}

function Index() {
  const active = useActiveChapter();
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [message, setMessage] = useState("");
  const [statusText, setStatusText] = useState("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setStatusText("Sending...");

    try {
      const res = await fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({
          access_key: "06784c9e-b5dc-4a33-bd00-e7a3c3fd0bee",
          name: name,
          email: email,
          message: message,
        }),
      });
      
      const data = await res.json();
      
      if (data.success) {
        setStatusText("Thank you! Your message has been emailed to Purva.");
        setTimeout(() => {
          setIsModalOpen(false);
          setStatusText("");
          setName("");
          setEmail("");
          setMessage("");
        }, 2000);
      } else {
        setStatusText("Failed to send. Try again.");
      }
    } catch (err) {
      setStatusText("Failed to send. Try again.");
    }
  };
  const { data: stats, isLoading } = useQuery({
    queryKey: ["stats-data"],
    queryFn: async () => {
      const response = await fetch('https://purva-agrawal-portfolio.onrender.com/api/stats');
      return response.json();
    },
  });
  return (
    <div className="min-h-screen bg-background">
      <a
        href="#main"
        className="sr-only focus:not-sr-only focus:fixed focus:top-4 focus:left-4 focus:z-50 focus:rounded-full focus:bg-accent focus:px-4 focus:py-2 focus:text-sm focus:text-accent-foreground"
      >
        Skip to content
      </a>

      {/* Nav */}
      <header className="fixed inset-x-0 top-0 z-40 px-4 pt-4 sm:px-6">
        <nav
          aria-label="Primary"
          className="mx-auto grid max-w-6xl grid-cols-[minmax(0,1fr)_auto] items-center gap-3 rounded-full border border-border bg-card/85 px-4 py-2.5 backdrop-blur-md sm:px-5"
        >
          <div className="flex min-w-0 items-center gap-6">
            <a href="#main" className="font-display truncate text-base font-bold sm:text-lg">
              Purva Agrawal
            </a>
            <ul className="hidden items-center gap-1 md:flex">
              {NAV.map((l) => (
                <li key={l.href}>
                  <a
                    href={l.href}
                    className="rounded-full px-3 py-1.5 text-sm text-muted-foreground transition-colors hover:bg-secondary hover:text-foreground"
                  >
                    {l.label}
                  </a>
                </li>
              ))}
            </ul>
          </div>
          <a
            href="#"
            onClick={() => setIsModalOpen(true)}
            className="shrink-0 rounded-full bg-ink px-4 py-2 text-sm font-medium text-background transition-transform hover:-translate-y-0.5 sm:px-5"
          >
            Let's Talk
          </a>
        </nav>
      </header>

      <main id="main">
        {/* Hero */}
        <section className="mx-auto max-w-6xl px-5 pt-32 pb-16 sm:px-6 sm:pt-40 md:pb-24">
          <Reveal>
            <span className="inline-flex items-center gap-2 rounded-full border border-border bg-accent-soft px-3 py-1 text-xs font-medium tracking-[0.14em] text-accent uppercase">
              Junior UI/UX Designer
            </span>
          </Reveal>
          <Reveal delay={80}>
            <h1 className="mt-6 max-w-4xl text-[2.6rem] leading-[0.95] font-bold sm:text-6xl md:text-7xl lg:text-[5.5rem]">
              Designing interfaces people don't have to think about.
            </h1>
          </Reveal>
          <Reveal delay={160}>
            <p className="mt-7 max-w-xl text-base leading-relaxed text-muted-foreground sm:text-lg">
              I'm Purva — a UI/UX designer crafting high-fidelity, research-backed interfaces in
              Figma, from first wireframe to production-ready handoff.
            </p>
          </Reveal>
          <Reveal delay={220}>
            <div className="mt-9 flex flex-wrap gap-3">
              <a
                href="#work"
                className="group inline-flex items-center gap-2 rounded-full bg-accent px-6 py-3 text-sm font-medium text-accent-foreground transition-transform hover:-translate-y-0.5"
              >
                View My Work
                <ArrowDown className="size-4 transition-transform group-hover:translate-y-0.5" />
              </a>
              <button
                onClick={() => window.open("https://purva-agrawal-portfolio.onrender.com/api/resume", "_blank")}
                className="inline-flex items-center gap-2 rounded-full border border-ink px-6 py-3 text-sm font-medium text-foreground transition-colors hover:bg-secondary cursor-pointer"
              >
                Download Resume
              </button>
            </div>
          </Reveal>

          <Reveal delay={280}>
            <dl className="mt-16 grid gap-px overflow-hidden rounded-2xl border border-border bg-border sm:grid-cols-3">
              {isLoading ? (
                <div className="bg-card p-6 col-span-3 text-center text-muted-foreground">
                  Loading stats...
                </div>
              ) : (
                stats?.map((s: { label: string; value: string }) => (
                  <div key={s.label} className="bg-card p-6">
                    <dt className="font-display text-3xl font-bold sm:text-4xl">{s.value}</dt>
                    <dd className="mt-2 text-sm text-muted-foreground">{s.label}</dd>
                  </div>
                ))
              )}
            </dl>
          </Reveal>
        </section>

        {/* About */}
        <Section id="about" index="01" title="About">
          <div className="grid gap-10 md:grid-cols-[1.4fr_1fr]">
            <Reveal className="space-y-5 text-lg leading-relaxed text-foreground">
              <p>
                I'm a junior UI/UX designer with a soft spot for typography, visual hierarchy and
                component-based design systems — the unglamorous parts that quietly make a product
                feel right.
              </p>
              <p className="text-muted-foreground">
                My day-to-day is high-fidelity mockups, responsive layouts and production-ready
                assets in Figma. I care about interfaces that look good and still pass an
                accessibility check — brand aesthetics and usability aren't a trade-off if you plan
                for both early.
              </p>
            </Reveal>
            <Reveal delay={120} className="space-y-4">
              <InfoRow label="Based in" value="Pune, Maharashtra, India" />
              <InfoRow label="Focus" value="Product UI, design systems, UX research" />
              <InfoRow label="Availability" value="Open to junior design roles" />
            </Reveal>
          </div>
        </Section>

        {/* Skills */}
        <Section id="skills" index="02" title="Skills">
          <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
            {SKILLS.map((s, i) => (
              <Reveal
                key={s.group}
                delay={i * 80}
                className="shadow-card rounded-2xl border border-border bg-card p-6 transition-transform hover:-translate-y-1"
              >
                <h3 className="text-lg font-bold">{s.group}</h3>
                <ul className="mt-4 space-y-2.5">
                  {s.items.map((it) => (
                    <li key={it} className="flex gap-2.5 text-sm text-muted-foreground">
                      <span aria-hidden className="mt-2 size-1.5 shrink-0 rounded-full bg-accent" />
                      {it}
                    </li>
                  ))}
                </ul>
              </Reveal>
            ))}
          </div>
        </Section>

        {/* Experience */}
        <Section id="experience" index="03" title="Experience">
          <Reveal className="shadow-card rounded-3xl border border-border bg-card p-6 sm:p-9">
            <div className="grid grid-cols-[minmax(0,1fr)_auto] items-start gap-4 sm:flex sm:items-center sm:justify-between">
              <div className="min-w-0">
                <h3 className="text-2xl font-bold sm:text-3xl">UI/UX Design Intern</h3>
                <p className="mt-1 text-muted-foreground">Engineer Sahab Education</p>
              </div>
              <span className="shrink-0 rounded-full bg-accent-soft px-3 py-1 text-xs font-medium text-accent">
                6 Months
              </span>
            </div>
            <ul className="mt-7 space-y-4">
              {EXPERIENCE.map((e) => (
                <li
                  key={e}
                  className="flex gap-3 border-t border-border pt-4 text-sm leading-relaxed text-muted-foreground sm:text-base"
                >
                  <span aria-hidden className="mt-2 size-1.5 shrink-0 rounded-full bg-accent" />
                  {e}
                </li>
              ))}
            </ul>
          </Reveal>
        </Section>

        {/* Case study */}
        <Section id="work" index="04" title="Aqualogica × KwikPass" subtitle="Featured case study">
          <Reveal className="max-w-2xl text-lg leading-relaxed text-muted-foreground">
            A UX audit and redesign of Aqualogica's (a Honasa Consumer brand) registration flow and
            e-commerce shopping experience — applying core UX laws to simplify decisions and sharpen
            visual hierarchy.
          </Reveal>

          <div className="mt-14 grid gap-10 lg:grid-cols-[200px_minmax(0,1fr)]">
            {/* Sticky chapter progress */}
            <aside className="hidden lg:block">
              <ol className="sticky top-32 space-y-3" aria-label="Case study chapters">
                {CHAPTERS.map((c, i) => (
                  <li key={c.n}>
                    <a
                      href={`#chapter-${i + 1}`}
                      aria-current={active === i ? "true" : undefined}
                      className={`flex items-center gap-3 rounded-lg py-1.5 text-sm transition-colors ${
                        active === i
                          ? "font-medium text-foreground"
                          : "text-muted-foreground hover:text-foreground"
                      }`}
                    >
                      <span
                        aria-hidden
                        className={`h-px transition-all ${
                          active === i ? "w-8 bg-accent" : "w-4 bg-border"
                        }`}
                      />
                      {c.n} {c.shortName}
                    </a>
                  </li>
                ))}
              </ol>
            </aside>

            <div className="space-y-14">
              {CHAPTERS.map((c, i) => (
                <Reveal
                  key={c.n}
                  as="article"
                  id={`chapter-${i + 1}`}
                  className="shadow-card grid scroll-mt-32 gap-8 rounded-3xl border border-border bg-card p-6 sm:p-9 md:grid-cols-[minmax(0,1fr)_340px]"
                >
                  <div className="flex flex-col justify-between">
                    <div>
                      <div className="flex items-baseline gap-3">
                        <span className="font-display text-sm font-bold text-accent">
                          Chapter {c.n}
                        </span>
                        <span aria-hidden className="h-px flex-1 bg-border" />
                      </div>
                      
                      <h3 className="mt-3 text-2xl font-bold sm:text-3xl">{c.name}</h3>
                      
                      <div className="mt-4 inline-flex items-center rounded-full bg-accent-soft px-3 py-1 text-xs font-semibold tracking-wide text-accent uppercase">
                        {c.law}
                      </div>

                      <div className="mt-6">
                        <dt className="text-xs font-semibold tracking-[0.14em] text-muted-foreground uppercase">
                          Annotation & Design Rationale
                        </dt>
                        <dd className="mt-2 text-base leading-relaxed text-foreground">
                          "{c.description}"
                        </dd>
                      </div>
                    </div>
                  </div>

                  <div className="overflow-hidden rounded-2xl border border-border bg-background flex items-center justify-center p-2">
                    <img
                      src={c.src}
                      alt={c.name}
                      className="w-full h-auto max-h-[460px] object-contain rounded-xl"
                    />
                  </div>
                </Reveal>
              ))}
            </div>
          </div>
        </Section>

        {/* Education */}
        <Section id="education" index="05" title="Education">
          <div className="grid gap-5 md:grid-cols-2">
            {EDUCATION.map((e, i) => (
              <Reveal
                key={e.degree}
                delay={i * 80}
                className="shadow-card rounded-2xl border border-border bg-card p-6 transition-transform hover:-translate-y-1"
              >
                <p className="text-sm text-muted-foreground">{e.period}</p>
                <h3 className="mt-2 text-xl font-bold">{e.degree}</h3>
                <p className="mt-1 text-muted-foreground">{e.school}</p>
                {e.note ? (
                  <p className="mt-3 inline-block rounded-full bg-accent-soft px-3 py-1 text-xs font-medium text-accent">
                    {e.note}
                  </p>
                ) : null}
              </Reveal>
            ))}
          </div>
        </Section>
      </main>

      {/* Contact */}
      <footer id="contact" className="scroll-mt-24 border-t border-border bg-secondary">
        <div className="mx-auto max-w-6xl px-5 py-20 sm:px-6 sm:py-28">
          <Reveal>
            <h2 className="max-w-3xl text-[2.2rem] leading-[1] font-bold sm:text-6xl">
              Let's build something people enjoy using.
            </h2>
          </Reveal>
          <Reveal delay={100}>
            <button
              onClick={() => setIsModalOpen(true)}
              className="group mt-9 inline-flex items-center gap-2 rounded-full bg-accent px-7 py-3.5 text-sm font-medium text-accent-foreground transition-transform hover:-translate-y-0.5 cursor-pointer"
            >
              Email Me
              <ArrowUpRight className="size-4 transition-transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5" />
            </button>
          </Reveal>
          <Reveal delay={160}>
            <ul className="mt-12 grid gap-4 border-t border-border pt-8 sm:grid-cols-3">
              <ContactItem icon={<MapPin className="size-4" />} text="Pune, Maharashtra, India" />
              <ContactItem
                icon={<Phone className="size-4" />}
                text="+91 70205 21085"
                href="tel:+917020521085"
              />
              <ContactItem
                icon={<Mail className="size-4" />}
                text="purvaagrawal48@gmail.com"
                href="mailto:purvaagrawal48@gmail.com"
              />
            </ul>
          </Reveal>
          <div className="mt-10 grid grid-cols-[minmax(0,1fr)_auto] items-center gap-4">
            <p className="truncate text-sm text-muted-foreground">
              © {new Date().getFullYear()} Purva Agrawal
            </p>
            <div className="flex shrink-0 gap-2">
              {[
                { name: "LinkedIn", url: "https://www.linkedin.com/in/purva-agrawalll/" },
                { name: "Behance", url: "https://www.behance.net/purvaagrawal3" }
              ].map((s) => (
                <a
                  key={s.name}
                  href={s.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="rounded-full border border-border px-4 py-2 text-sm transition-colors hover:bg-card hover:text-accent"
                >
                  {s.name}
                </a>
              ))}
            </div>
          </div>
        </div>
      </footer>
      {/* LET'S TALK MODAL POPUP */}
      {isModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm px-4">
          <div className="relative w-full max-w-md rounded-3xl border border-border bg-card p-6 sm:p-8 shadow-2xl">
            <div className="flex items-center justify-between">
              <h3 className="text-xl font-bold">Let's Talk</h3>
              <button
                onClick={() => setIsModalOpen(false)}
                className="rounded-full p-2 text-muted-foreground hover:bg-secondary"
              >
                ✕
              </button>
            </div>

            <form onSubmit={handleSubmit} className="mt-6 space-y-4">
              <div>
                <label className="block text-xs font-semibold tracking-wider text-muted-foreground uppercase mb-1">
                  Your Name
                </label>
                <input
                  type="text"
                  required
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  className="w-full rounded-xl border border-border bg-background px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-accent"
                  placeholder="Purva Agrawal"
                />
              </div>
              <div>
                <label className="block text-xs font-semibold tracking-wider text-muted-foreground uppercase mb-1">
                  Email Address
                </label>
                <input
                  type="email"
                  required
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="w-full rounded-xl border border-border bg-background px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-accent"
                  placeholder="you@example.com"
                />
              </div>
              <div>
                <label className="block text-xs font-semibold tracking-wider text-muted-foreground uppercase mb-1">
                  Message
                </label>
                <textarea
                  required
                  rows={4}
                  value={message}
                  onChange={(e) => setMessage(e.target.value)}
                  className="w-full rounded-xl border border-border bg-background px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-accent"
                  placeholder="Tell me about your project..."
                />
              </div>

              <button
                type="submit"
                className="w-full rounded-full bg-accent py-3 text-sm font-medium text-accent-foreground transition-transform hover:-translate-y-0.5"
              >
                Send Message
              </button>

              {statusText && (
                <p className="text-center text-sm font-medium text-accent mt-2">{statusText}</p>
              )}
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

function Section({
  id,
  index,
  title,
  subtitle,
  children,
}: {
  id: string;
  index: string;
  title: string;
  subtitle?: string;
  children: React.ReactNode;
}) {
  return (
    <section id={id} className="scroll-mt-24 border-t border-border">
      <div className="mx-auto max-w-6xl px-5 py-20 sm:px-6 sm:py-28">
        <Reveal className="mb-12">
          <p className="font-display text-sm font-bold text-accent">
            {index} {subtitle ? `— ${subtitle}` : ""}
          </p>
          <h2 className="mt-3 text-[2.2rem] leading-[1.02] font-bold sm:text-5xl">{title}</h2>
        </Reveal>
        {children}
      </div>
    </section>
  );
}

function InfoRow({ label, value }: { label: string; value: string }) {
  return (
    <div className="grid grid-cols-[minmax(0,1fr)_auto] gap-3 border-b border-border pb-3">
      <span className="text-sm text-muted-foreground">{label}</span>
      <span className="text-right text-sm font-medium">{value}</span>
    </div>
  );
}

function ContactItem({ icon, text, href }: { icon: React.ReactNode; text: string; href?: string }) {
  const inner = (
    <span className="flex min-w-0 items-center gap-3">
      <span className="shrink-0 text-accent">{icon}</span>
      <span className="truncate text-sm">{text}</span>
    </span>
  );
  return (
    <li>
      {href ? (
        <a href={href} className="transition-colors hover:text-accent">
          {inner}
        </a>
      ) : (
        inner
      )}
    </li>
  );
}
