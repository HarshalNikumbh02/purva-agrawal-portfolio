import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft, ArrowUp } from "lucide-react"; // <-- Added ArrowUp

// Importing all 20 images 
// (Make sure "truepick" exactly matches your folder capitalization!)
import img1 from "@/assets/truepick/1.png";
import img2 from "@/assets/truepick/2.png";
import img3 from "@/assets/truepick/3.png";
import img4 from "@/assets/truepick/4.png";
import img5 from "@/assets/truepick/5.png";
import img6 from "@/assets/truepick/6.png";
import img7 from "@/assets/truepick/7.png";
import img8 from "@/assets/truepick/8.png";
import img9 from "@/assets/truepick/9.png";
import img10 from "@/assets/truepick/10.png";
import img11 from "@/assets/truepick/11.png";
import img12 from "@/assets/truepick/12.png";
import img13 from "@/assets/truepick/13.png";
import img14 from "@/assets/truepick/14.png";
import img15 from "@/assets/truepick/15.png";
import img16 from "@/assets/truepick/16.png";
import img17 from "@/assets/truepick/17.png";
import img18 from "@/assets/truepick/18.png";
import img19 from "@/assets/truepick/19.png";
import img20 from "@/assets/truepick/20.png";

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

      {/* Back to Top Button */}
      <button 
            onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
            className="mt-10 inline-flex items-center gap-2 rounded-full border border-[#D4E4FF] bg-white px-8 py-3 text-sm font-bold tracking-wide text-[#0B62C7] shadow-sm transition-all hover:-translate-y-1 hover:shadow-md"
          >
            <ArrowUp className="size-4" />
            Back to Top
          </button>
    </div>
  );
}