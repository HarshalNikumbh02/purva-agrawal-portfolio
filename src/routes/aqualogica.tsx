import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft } from "lucide-react";
import heroDevices from "@/assets/hero-devices.png";

// Case Study Slices
import cs2 from "@/assets/cs2.png";
import cs3 from "@/assets/cs3.png";
import cs4 from "@/assets/cs4.png";
import cs5 from "@/assets/cs5.png";
import cs6 from "@/assets/cs6.png";
import cs7 from "@/assets/cs7.png";
import cs8 from "@/assets/cs8.png";
import cs9 from "@/assets/cs9.png";
import cs10 from "@/assets/cs10.png";
import cs11 from "@/assets/cs11.png";
import cs12 from "@/assets/cs12.png";
import cs13 from "@/assets/cs13.png";
import cs14 from "@/assets/cs14.png";
import cs15 from "@/assets/cs15.png";
import cs16 from "@/assets/cs16.png";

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

      {/* Case Study Images */}
      <main className="flex flex-col items-center bg-[#F4F7F9] px-5 py-16 sm:px-10">
        <div className="w-full max-w-6xl space-y-12 sm:space-y-16">
          <img src={cs2} alt="Project Overview" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs3} alt="The Challenge 1" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs4} alt="The Challenge 2" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs5} alt="The Challenge 3" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs6} alt="Design System 1" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs7} alt="Design System 2" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs8} alt="Design System 3" className="w-full h-auto rounded-[2rem] shadow-sm border border-slate-200" />
          <img src={cs9} alt="The Redesign 1" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs10} alt="The Redesign 2" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs11} alt="The Redesign 3" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs12} alt="The Redesign 4" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs13} alt="The Redesign 5" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs14} alt="The Redesign 6" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs15} alt="The Redesign 7" className="w-full h-auto rounded-[2rem] shadow-sm" />
          <img src={cs16} alt="The Comparison" className="w-full h-auto rounded-[2rem] shadow-sm" />
        </div>
      </main>
    </div>
  );
}