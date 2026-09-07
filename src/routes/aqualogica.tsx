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
        {/* Section 02: Project Overview */}
        <section className="bg-[#F4F7F9] px-5 py-20 sm:px-10 sm:py-32">
          <div className="mx-auto max-w-5xl">
            {/* Section Tag */}
            <div className="mb-12 inline-flex items-center gap-3">
              <span className="flex size-8 items-center justify-center rounded-full bg-[#D4E4FF] text-sm font-bold text-[#0B3C7C]">
                02
              </span>
              <span className="font-display font-bold text-foreground sm:text-lg">
                Project <span className="text-[#0B62C7]">Overview</span>
              </span>
            </div>

            {/* Intro Text */}
            <div className="mx-auto max-w-4xl text-center">
              <h2 className="mb-8 font-display text-3xl font-bold text-foreground sm:text-4xl">
                About the Project
              </h2>
              <p className="text-lg leading-relaxed text-slate-700 sm:text-2xl sm:leading-snug">
                Aqualogica is a skincare and wellness e-commerce brand. <br className="hidden sm:block" />
                As a UI/UX Designer, I redesigned Aqualogica's e-commerce experience to make shopping simpler and more intuitive. <br className="hidden sm:block" />
                I improved product discovery, hierarchy, navigation, and usability while preserving the brand's identity.
              </p>
            </div>

            {/* Metadata Grid (Natively Coded) */}
            <div className="mt-20 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
              <div className="flex items-center gap-4 rounded-2xl border border-slate-200 bg-white/60 p-6 shadow-sm backdrop-blur-sm">
                <div className="flex size-12 shrink-0 items-center justify-center rounded-full bg-[#E6F0FF] text-[#0B62C7]">
                  <User className="size-6" />
                </div>
                <div>
                  <p className="font-bold text-foreground">Role</p>
                  <p className="text-sm text-slate-600">UX/UI Designer</p>
                </div>
              </div>

              <div className="flex items-center gap-4 rounded-2xl border border-slate-200 bg-white/60 p-6 shadow-sm backdrop-blur-sm">
                <div className="flex size-12 shrink-0 items-center justify-center rounded-full bg-[#E0E7FF] text-[#4F46E5]">
                  <Calendar className="size-6" />
                </div>
                <div>
                  <p className="font-bold text-foreground">Timeline</p>
                  <p className="text-sm text-slate-600">3 Weeks</p>
                </div>
              </div>

              <div className="flex items-center gap-4 rounded-2xl border border-slate-200 bg-white/60 p-6 shadow-sm backdrop-blur-sm">
                <div className="flex size-12 shrink-0 items-center justify-center rounded-full bg-[#FFE4E6] text-[#E11D48]">
                  <PenTool className="size-6" />
                </div>
                <div>
                  <p className="font-bold text-foreground">Tool</p>
                  <p className="text-sm text-slate-600">Figma</p>
                </div>
              </div>

              <div className="flex items-center gap-4 rounded-2xl border border-slate-200 bg-white/60 p-6 shadow-sm backdrop-blur-sm">
                <div className="flex size-12 shrink-0 items-center justify-center rounded-full bg-[#FFEDD5] text-[#EA580C]">
                  <Target className="size-6" />
                </div>
                <div>
                  <p className="font-bold text-foreground">Project Type</p>
                  <p className="text-sm text-slate-600">Personal Redesign</p>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Section 03: The Challenge */}
        <section className="bg-white px-5 py-20 sm:px-10 sm:py-32">
          <div className="mx-auto max-w-6xl">
            <div className="mb-8 inline-flex items-center gap-3">
              <span className="flex size-8 items-center justify-center rounded-full bg-[#D4E4FF] text-sm font-bold text-[#0B3C7C]">
                03
              </span>
              <span className="font-display font-bold text-foreground uppercase tracking-wider sm:text-lg">
                The Challenge
              </span>
            </div>
            
            <p className="mb-16 max-w-4xl text-lg text-slate-700 sm:text-xl">
              During the audit, I identified friction across key shopping touchpoints—from registration and product discovery to product evaluation and checkout.
            </p>

            <div className="space-y-12 rounded-3xl bg-[#F4F7F9] p-4 sm:p-10">
              <img src={cs3} alt="Conversion Friction and Visual Hierarchy" className="w-full h-auto rounded-xl shadow-sm" />
              <img src={cs4} alt="Scattered Information Discovery" className="w-full h-auto rounded-xl shadow-sm" />
              <img src={cs5} alt="Product Evaluation Friction" className="w-full h-auto rounded-xl shadow-sm" />
            </div>
          </div>
        </section>

        {/* Section 04: The Redesign */}
        <section className="bg-[#F4F7F9] px-5 py-20 sm:px-10 sm:py-32">
          <div className="mx-auto max-w-6xl">
            <div className="mb-16 inline-flex items-center gap-3">
              <span className="flex size-8 items-center justify-center rounded-full bg-[#D4E4FF] text-sm font-bold text-[#0B3C7C]">
                04
              </span>
              <span className="font-display font-bold text-foreground uppercase tracking-wider sm:text-lg">
                The Redesign
              </span>
            </div>

            <div className="rounded-3xl bg-white p-4 shadow-sm sm:p-10">
              <img src={cs6} alt="Best Sellers Redesign applying Hick's Law" className="w-full h-auto rounded-xl" />
            </div>
          </div>
        </section>

      </main>
    </div>
  );
}