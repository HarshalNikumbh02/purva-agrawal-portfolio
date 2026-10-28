import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft } from "lucide-react";

// Importing all 20 images exactly as named
import img1 from "@/assets/Truepick/1.png";
import img2 from "@/assets/Truepick/2.png";
import img3 from "@/assets/Truepick/3.png";
import img4 from "@/assets/Truepick/4.png";
import img5 from "@/assets/Truepick/5.png";
import img6 from "@/assets/Truepick/6.png";
import img7 from "@/assets/Truepick/7.png";
import img8 from "@/assets/Truepick/8.png";
import img9 from "@/assets/Truepick/9.png";
import img10 from "@/assets/Truepick/10.png";
import img11 from "@/assets/Truepick/11.png";
import img12 from "@/assets/Truepick/12.png";
import img13 from "@/assets/Truepick/13.png";
import img14 from "@/assets/Truepick/14.png";
import img15 from "@/assets/Truepick/15.png";
import img16 from "@/assets/Truepick/16.png";
import img17 from "@/assets/Truepick/17.png";
import img18 from "@/assets/Truepick/18.png";
import img19 from "@/assets/Truepick/19.png";
import img20 from "@/assets/Truepick/20.png";

export const Route = createFileRoute("/truepick")({
  head: () => ({
    meta: [{ title: "TruePick UI/UX Case Study — Purva Agrawal" }],
  }),
  component: TruePickCaseStudy,
});

const IMAGES = [
  img1, img2, img3, img4, img5, img6, img7, img8, img9, img10,
  img11, img12, img13, img14, img15, img16, img17, img18, img19, img20
];

function TruePickCaseStudy() {
  return (
    <div className="min-h-screen bg-[#F5F3EE]">
      {/* Top Navigation Bar */}
      <nav className="sticky top-0 z-50 flex items-center justify-between border-b border-border bg-card/85 px-6 py-4 backdrop-blur-md">
        <Link
          to="/"
          className="group flex items-center gap-2 text-sm font-medium text-muted-foreground transition-colors hover:text-foreground"
        >
          <ArrowLeft className="size-4 transition-transform group-hover:-translate-x-1" />
          Back to Portfolio
        </Link>
        <div className="font-display text-sm font-bold tracking-wider text-foreground">
          TruePick Case Study
        </div>
        <div className="w-32" /> {/* Spacer to keep title perfectly centered */}
      </nav>

      {/* Case Study Images (Stacked vertically with no gaps) */}
      <main className="mx-auto max-w-5xl px-4 py-12 sm:px-6 md:py-20">
        <div className="flex flex-col items-center overflow-hidden rounded-[2rem] border border-border bg-card shadow-2xl">
          {IMAGES.map((src, index) => (
            <img
              key={index}
              src={src}
              alt={`TruePick Case Study Screen ${index + 1}`}
              className="block h-auto w-full object-contain"
            />
          ))}
        </div>
      </main>
    </div>
  );
}