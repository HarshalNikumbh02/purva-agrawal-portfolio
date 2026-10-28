import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft, ArrowUp } from "lucide-react"; // <-- Added ArrowUp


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
  component: TruePickCaseStudy,
});

const IMAGES = [
  img1,
  img2,
  img3,
  img4,
  img5,
  img6,
  img7,
  img8,
  img9,
  img10,
  img11,
  img12,
  img13,
  img14,
  img15,
  img16,
  img17,
  img18,
  img19,
  img20,
];

function TruePickCaseStudy() {
  // Function to smoothly scroll back to the top of the page
  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <div className="relative min-h-screen bg-[#F5F3EE]">
      {/* Top Navigation Bar */}
      <nav className="sticky top-0 z-50 flex items-center justify-between border-b border-border bg-card/85 px-6 py-4 backdrop-blur-md">
        <Link
          to="/"
          hash="work"
          className="group flex items-center gap-2 text-sm font-medium text-muted-foreground transition-colors hover:text-foreground"
        >
          <ArrowLeft className="size-4 transition-transform group-hover:-translate-x-1" />
          Back to Portfolio
        </Link>
        <div className="font-display text-sm font-bold tracking-wider text-foreground">
          TruePick Case Study
        </div>
        <div className="w-32" /> {/* Spacer to keep title centered */}
      </nav>

      {/* Full Screen Showcase */}
      <main className="w-full">
        <div className="flex w-full flex-col">
          {IMAGES.map((src, index) => (
            <img
              key={index}
              src={src}
              alt={`TruePick Case Study Screen ${index + 1}`}
              className="block h-auto w-full object-cover"
            />
          ))}
        </div>
      </main>

      <div className="flex w-full justify-center pb-12 pt-8">
        <button
          onClick={() => window.scrollTo({ top: 0, behavior: "smooth" })}
          className="mt-10 inline-flex items-center gap-2 rounded-full border border-[#D4E4FF] bg-white px-8 py-3 text-sm font-bold tracking-wide text-[#0B62C7] shadow-sm transition-all hover:-translate-y-1 hover:shadow-md"
        >
          <ArrowUp className="size-4" />
          Back to Top
        </button>
      </div>
    </div>
  );
}
