import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft, ArrowUp } from "lucide-react";
import heroDevices from "@/assets/Aqualogica/hero-devices.png";

// Case Study Slices
import cs2 from "@/assets/Aqualogica/cs2.png";
import cs3 from "@/assets/Aqualogica/cs3.png";
import cs4 from "@/assets/Aqualogica/cs4.png";
import cs5 from "@/assets/Aqualogica/cs5.png";
import cs6 from "@/assets/Aqualogica/cs6.png";
import cs7 from "@/assets/Aqualogica/cs7.png";
import cs8 from "@/assets/Aqualogica/cs8.png";
import cs9 from "@/assets/Aqualogica/cs9.png";
import cs10 from "@/assets/Aqualogica/cs10.png";
import cs11 from "@/assets/Aqualogica/cs11.png";
import cs12 from "@/assets/Aqualogica/cs12.png";
import cs13 from "@/assets/Aqualogica/cs13.png";
import cs14 from "@/assets/Aqualogica/cs14.png";
import cs15 from "@/assets/Aqualogica/cs15.png";
import cs16 from "@/assets/Aqualogica/cs16.png";
import Purva from "@/assets/Aqualogica/Purva.png";

export const Route = createFileRoute("/aqualogica")({
  component: AqualogicaCaseStudy,
});

function AqualogicaCaseStudy() {
  return (
    <div className="min-h-screen bg-[#F0F7FF]">
      {/* Glassmorphism Navigation (Now Fixed to top) */}
      {/* Top Navigation Bar */}
      <nav className="sticky top-0 z-50 flex items-center justify-between border-b border-border bg-card/85 px-6 py-4 backdrop-blur-md">
        <Link
          to="/"
          hash="work"
          className="group flex w-36 items-center gap-2 text-sm font-medium text-muted-foreground transition-colors hover:text-foreground"
        >
          <ArrowLeft className="size-4 transition-transform group-hover:-translate-x-1" />
          Back to Portfolio
        </Link>
        <div className="font-display text-sm font-bold tracking-wider text-foreground text-center">
          Aqualogica Case Study
        </div>
        <div className="w-36" /> {/* Hidden spacer to keep the title perfectly centered */}
      </nav>

      {/* Hero Section (Updated to solid #F0F7FF background) */}
      <header className="relative overflow-hidden bg-[#F0F7FF] px-5 pt-28 pb-16 sm:px-10 sm:pt-36 md:pt-40 md:pb-32">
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
              <div className="size-14 shrink-0 overflow-hidden rounded-full border-2 border-white bg-slate-200 shadow-sm">
                <img 
                  src={Purva} 
                  alt="Purva Agrawal" 
                  className="h-full w-full object-cover" 
                />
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

      {/* Case Study Images - Seamlessly Stacked */}
      <main className="mx-auto flex max-w-[1440px] flex-col w-full bg-[#F4F7F9]">
        <img src={cs2} alt="Project Overview" className="w-full h-auto block" />
        <img src={cs3} alt="The Challenge 1" className="w-full h-auto block" />
        <img src={cs4} alt="The Challenge 2" className="w-full h-auto block" />
        <img src={cs5} alt="The Challenge 3" className="w-full h-auto block" />
        <img src={cs6} alt="Design System 1" className="w-full h-auto block" />
        <img src={cs7} alt="Design System 2" className="w-full h-auto block" />
        <img src={cs8} alt="Design System 3" className="w-full h-auto block" />
        <img src={cs9} alt="The Redesign 1" className="w-full h-auto block" />
        <img src={cs10} alt="The Redesign 2" className="w-full h-auto block" />
        <img src={cs11} alt="The Redesign 3" className="w-full h-auto block" />
        <img src={cs12} alt="The Redesign 4" className="w-full h-auto block" />
        <img src={cs13} alt="The Redesign 5" className="w-full h-auto block" />
        <img src={cs14} alt="The Redesign 6" className="w-full h-auto block" />
        <img src={cs15} alt="The Redesign 7" className="w-full h-auto block" />
        <img src={cs16} alt="The Comparison" className="w-full h-auto block" />
       {/* Hardcoded Thank You Section */}
        <div className="flex w-full flex-col items-center justify-center bg-[#F0F7FF] py-24 sm:py-32 px-5 text-center">
          <h2 className="font-display text-5xl font-bold tracking-tight text-[#0B3C7C] sm:text-7xl">
            Thank You
          </h2>
          <p className="mt-4 text-lg font-medium text-slate-500 sm:text-xl">
            for reviewing my case study.
          </p>
          
            <button 
              onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
              className="mt-10 inline-flex items-center gap-2 rounded-full border border-[#D4E4FF] bg-white px-8 py-3 text-sm font-bold tracking-wide text-[#0B62C7] shadow-sm transition-all hover:-translate-y-1 hover:shadow-md"
            >
              <ArrowUp className="size-4" />
              Back to Top
            </button>
        </div>

      </main>
    </div>
  );
}