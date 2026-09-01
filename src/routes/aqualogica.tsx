import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft } from "lucide-react";
// Import the transparent PNG you just saved
import heroDevices from "@/assets/hero-devices.png";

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

      {/* Hero Section */}
      <header className="relative overflow-hidden bg-gradient-to-br from-[#E6F0FF] to-[#F4F8FF] px-5 py-16 sm:px-10 sm:py-24 md:py-32">
        <div className="mx-auto flex max-w-7xl flex-col items-center gap-16 lg:flex-row lg:justify-between lg:gap-8">
          
          {/* Left Column: Text & Context */}
          <div className="w-full max-w-2xl lg:w-1/2">
            {/* Tag */}
            <div className="inline-flex items-center gap-3 rounded-full bg-white/60 py-2 pl-2 pr-5 shadow-sm backdrop-blur-sm">
              <span className="flex size-7 items-center justify-center rounded-full bg-[#D4E4FF] text-xs font-bold text-[#0B3C7C]">
                01
              </span>
              <span className="text-sm font-semibold tracking-wide text-foreground">
                Case Study
              </span>
            </div>

            {/* Title */}
            <h1 className="mt-8 font-display text-5xl font-bold leading-[1.1] tracking-tight text-foreground sm:text-6xl lg:text-7xl">
              <span className="text-[#0B62C7]">Aqualogica</span>
              <br />
              E-commerce Experience Redesign
            </h1>

            {/* Description */}
            <p className="mt-8 text-lg leading-relaxed text-slate-600 sm:text-xl">
              A focused redesign of Aqualogica's shopping experience, aimed at
              improving clarity, discoverability, and checkout flow across 8 key
              touchpoints.
            </p>

            {/* Author Block */}
            <div className="mt-12 flex items-center gap-4">
              {/* Add your profile picture here later! */}
              <div className="size-14 shrink-0 rounded-full bg-slate-300 border-2 border-white shadow-sm overflow-hidden">
                {/* <img src={profilePic} alt="Purva Agrawal" className="w-full h-full object-cover" /> */}
              </div>
              <div>
                <p className="font-display font-bold text-foreground">Purva Agrawal</p>
                <p className="text-sm font-medium text-slate-500">UI/UX Designer</p>
              </div>
            </div>
          </div>

          {/* Right Column: Devices Image */}
          <div className="w-full max-w-3xl lg:w-1/2">
            <img
              src={heroDevices}
              alt="Aqualogica Interface Preview"
              className="w-full h-auto drop-shadow-2xl hover:-translate-y-2 transition-transform duration-700"
            />
          </div>

        </div>
      </header>

      {/* Main Content (We will build the next sections here) */}
      <main className="mx-auto max-w-4xl px-5 pt-20 sm:px-10">
        <p className="text-center text-muted-foreground">Ready for the next section!</p>
      </main>
      
    </div>
  );
}