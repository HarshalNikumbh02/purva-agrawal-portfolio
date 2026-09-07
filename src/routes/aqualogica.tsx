import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft, User, Calendar, PenTool, Target } from "lucide-react";
import heroDevices from "@/assets/hero-devices.png";
import cs3 from "@/assets/cs3.png";
import cs4 from "@/assets/cs4.png";
import cs5 from "@/assets/cs5.png";
import cs6 from "@/assets/cs6.png";

export const Route = createFileRoute("/aqualogica")({
  component: AqualogicaCaseStudy,
});

function AqualogicaCaseStudy() {
  return (
    <div className="min-h-screen bg-background pb-32">
      {/* Navigation */}
      <nav className="sticky top-0 z-40 border-b border-border bg-background/80 px-5 py-4 backdrop-blur-md">
        <div className="mx-auto max-w-7xl">
          <Link
            to="/"
            className="inline-flex items-center gap-2 text-sm font-medium text-muted-foreground transition-colors hover:text-foreground hover:text-accent"
          >
            <ArrowLeft className="size-4" />
            Back to Portfolio
          </Link>
        </div>
      </nav>

      {/* Hero Section (01) */}
      <header className="relative overflow-hidden bg-gradient-to-br from-[#E6F0FF] to-[#F4F8FF] px-5 py-16 sm:px-10 sm:py-24 md:py-32">
        <div className="mx-auto flex max-w-7xl flex-col items-center gap-16 lg:flex-row lg:justify-between lg:gap-8">
          <div className="w-full max-w-2xl lg:w-1/2">
            <div className="inline-flex items-center gap-3 rounded-full bg-white/60 py-2 pl-2 pr-5 shadow-sm backdrop-blur-sm">
              <span className="flex size-7 items-center justify-center rounded-full bg-[#D4E4FF] text-xs font-bold text-[#0B3C7C]">
                01
              </span>
              <span className="text-sm font-semibold tracking-wide text-foreground">
                Case Study
              </span>
            </div>
            <h1 className="mt-8 font-display text-5xl font-bold leading-[1.1] tracking-tight text-foreground sm:text-6xl lg:text-7xl">
              <span className="text-[#0B62C7]">Aqualogica</span>
              <br />
              E-commerce Experience Redesign
            </h1>
            <p className="mt-8 text-lg leading-relaxed text-slate-600 sm:text-xl">
              A focused redesign of Aqualogica's shopping experience, aimed at
              improving clarity, discoverability, and checkout flow across 8 key
              touchpoints.
            </p>
            <div className="mt-12 flex items-center gap-4">
              <div className="size-14 shrink-0 rounded-full bg-[#0B62C7] flex items-center justify-center text-white font-bold border-2 border-white shadow-sm overflow-hidden">
                PA
              </div>
              <div>
                <p className="font-display font-bold text-foreground">Purva Agrawal</p>
                <p className="text-sm font-medium text-slate-500">UI/UX Designer</p>
              </div>
            </div>
          </div>
          <div className="w-full max-w-3xl lg:w-1/2">
            <img
              src={heroDevices}
              alt="Aqualogica Interface Preview"
              className="w-full h-auto drop-shadow-2xl hover:-translate-y-2 transition-transform duration-700"
            />
          </div>
        </div>
      </header>

      <main>
        {/* Section 02: Project Overview (Already hardcoded natively!) */}
        <section className="bg-[#F4F7F9] px-5 py-20 sm:px-10 sm:py-32">
          <div className="mx-auto max-w-5xl">
            <div className="mb-12 inline-flex items-center gap-3">
              <span className="flex size-8 items-center justify-center rounded-full bg-[#D4E4FF] text-sm font-bold text-[#0B3C7C]">02</span>
              <span className="font-display font-bold text-foreground sm:text-lg">Project <span className="text-[#0B62C7]">Overview</span></span>
            </div>

            <div className="mx-auto max-w-4xl text-center">
              <h2 className="mb-8 font-display text-3xl font-bold text-foreground sm:text-4xl">About the Project</h2>
              <p className="text-lg leading-relaxed text-slate-700 sm:text-2xl sm:leading-snug">
                Aqualogica is a skincare and wellness e-commerce brand. <br className="hidden sm:block" />
                As a UI/UX Designer, I redesigned Aqualogica's e-commerce experience to make shopping simpler and more intuitive. <br className="hidden sm:block" />
                I improved product discovery, hierarchy, navigation, and usability while preserving the brand's identity.
              </p>
            </div>

            <div className="mt-20 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
              <div className="flex items-center gap-4 rounded-2xl border border-slate-200 bg-white/60 p-6 shadow-sm backdrop-blur-sm">
                <div className="flex size-12 shrink-0 items-center justify-center rounded-full bg-[#E6F0FF] text-[#0B62C7]"><User className="size-6" /></div>
                <div><p className="font-bold text-foreground">Role</p><p className="text-sm text-slate-600">UX/UI Designer</p></div>
              </div>
              <div className="flex items-center gap-4 rounded-2xl border border-slate-200 bg-white/60 p-6 shadow-sm backdrop-blur-sm">
                <div className="flex size-12 shrink-0 items-center justify-center rounded-full bg-[#E0E7FF] text-[#4F46E5]"><Calendar className="size-6" /></div>
                <div><p className="font-bold text-foreground">Timeline</p><p className="text-sm text-slate-600">3 Weeks</p></div>
              </div>
              <div className="flex items-center gap-4 rounded-2xl border border-slate-200 bg-white/60 p-6 shadow-sm backdrop-blur-sm">
                <div className="flex size-12 shrink-0 items-center justify-center rounded-full bg-[#FFE4E6] text-[#E11D48]"><PenTool className="size-6" /></div>
                <div><p className="font-bold text-foreground">Tool</p><p className="text-sm text-slate-600">Figma</p></div>
              </div>
              <div className="flex items-center gap-4 rounded-2xl border border-slate-200 bg-white/60 p-6 shadow-sm backdrop-blur-sm">
                <div className="flex size-12 shrink-0 items-center justify-center rounded-full bg-[#FFEDD5] text-[#EA580C]"><Target className="size-6" /></div>
                <div><p className="font-bold text-foreground">Project Type</p><p className="text-sm text-slate-600">Personal Redesign</p></div>
              </div>
            </div>
          </div>
        </section>

        {/* Section 03: The Challenge (Hardcoded Layout) */}
        <section className="bg-white px-5 py-20 sm:px-10 sm:py-32">
          <div className="mx-auto max-w-6xl">
            <div className="mb-8 inline-flex items-center gap-3">
              <span className="flex size-8 items-center justify-center rounded-full bg-[#D4E4FF] text-sm font-bold text-[#0B3C7C]">03</span>
              <span className="font-display font-bold text-foreground uppercase tracking-wider sm:text-lg">The Challenge</span>
            </div>
            
            <p className="mb-20 max-w-4xl text-lg text-slate-700 sm:text-xl">
              During the audit, I identified friction across key shopping touchpoints—from registration and product discovery to product evaluation and checkout.
            </p>

            {/* Hardcoded Annotation Rows */}
            <div className="space-y-24">
              
              {/* Row 1: Competing Visual Hierarchy */}
              <div className="flex flex-col items-center gap-8 md:flex-row md:justify-between">
                <div className="w-full rounded-2xl bg-[#F4F7F9] p-8 md:w-2/3 flex justify-center">
                   {/* Drop your clean UI image here later! */}
                   <div className="w-full max-w-2xl h-64 border-2 border-dashed border-slate-300 rounded-xl flex items-center justify-center text-slate-400 font-medium">Clean Product Grid UI Image</div>
                </div>
                <div className="w-full md:w-1/3 space-y-3">
                  <h3 className="font-display text-xl font-bold text-foreground">Competing Visual Hierarchy</h3>
                  <p className="text-slate-600">Multiple content elements compete for attention, making important shopping actions harder to identify.</p>
                </div>
              </div>

              {/* Row 2: Conversion Friction */}
              <div className="flex flex-col-reverse items-center gap-8 md:flex-row md:justify-between">
                <div className="w-full md:w-1/3 space-y-3">
                  <h3 className="font-display text-xl font-bold text-foreground">Conversion Friction & Checkout Distractions</h3>
                  <p className="text-slate-600">Registration and checkout interactions introduce unnecessary friction and competing elements, creating a less focused path to purchase.</p>
                </div>
                <div className="w-full rounded-2xl bg-[#F4F7F9] p-8 md:w-2/3 flex justify-center">
                   {/* Drop your clean UI image here later! */}
                   <div className="w-full max-w-2xl h-80 border-2 border-dashed border-slate-300 rounded-xl flex items-center justify-center text-slate-400 font-medium">Clean Checkout UI Image</div>
                </div>
              </div>

              {/* Row 3: Scattered Information */}
              <div className="flex flex-col-reverse items-center gap-8 md:flex-row md:justify-between">
                <div className="w-full md:w-1/3 space-y-3">
                  <h3 className="font-display text-xl font-bold text-foreground">Scattered Information</h3>
                  <p className="text-slate-600">Key discovery and product information is distributed across the experience, making products harder to find and evaluate.</p>
                </div>
                <div className="w-full rounded-2xl bg-[#F4F7F9] p-8 md:w-2/3 flex justify-center">
                   {/* Drop your clean UI image here later! */}
                   <div className="w-full max-w-2xl h-96 border-2 border-dashed border-slate-300 rounded-xl flex items-center justify-center text-slate-400 font-medium">Clean Product Page UI Image</div>
                </div>
              </div>

            </div>
          </div>
        </section>

        {/* Section 04: The Redesign (Hardcoded Layout) */}
        <section className="bg-[#F4F7F9] px-5 py-20 sm:px-10 sm:py-32">
          <div className="mx-auto max-w-6xl text-center">
            <div className="mb-16 inline-flex items-center gap-3">
              <span className="flex size-8 items-center justify-center rounded-full bg-[#D4E4FF] text-sm font-bold text-[#0B3C7C]">04</span>
              <span className="font-display font-bold text-foreground uppercase tracking-wider sm:text-lg">The Redesign</span>
            </div>

            <div className="rounded-3xl bg-white p-6 shadow-sm sm:p-12 mb-12 flex justify-center">
               {/* Drop your clean UI image here later! */}
               <div className="w-full max-w-4xl h-80 border-2 border-dashed border-slate-300 rounded-xl flex items-center justify-center text-slate-400 font-medium">Clean Best Sellers Redesign UI Image</div>
            </div>

            <div className="mx-auto max-w-3xl space-y-6">
              <h3 className="font-display text-2xl font-bold text-foreground">Best Sellers Section</h3>
              <p className="text-lg text-slate-700 leading-relaxed">
                Replacing cluttered, multi-tier product grids with a clean horizontal filter bar and high-contrast cards speeds up browsing and reduces decision fatigue for shoppers.
              </p>
              <div className="mt-8 inline-block rounded-xl bg-[#D4E4FF] px-6 py-3 font-display font-bold tracking-widest text-[#0B3C7C]">
                HICK'S LAW
              </div>
            </div>
          </div>
        </section>

      </main>
    </div>
  );
}