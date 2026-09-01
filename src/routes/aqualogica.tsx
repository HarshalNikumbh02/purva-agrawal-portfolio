import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft } from "lucide-react";

export const Route = createFileRoute("/aqualogica")({
  component: AqualogicaCaseStudy,
});

function AqualogicaCaseStudy() {
  return (
    <div className="min-h-screen bg-background">
      <nav className="sticky top-0 z-40 border-b border-border bg-background/80 px-5 py-4 backdrop-blur-md">
        <Link to="/" className="inline-flex items-center gap-2 text-sm font-medium text-muted-foreground hover:text-foreground">
          <ArrowLeft className="size-4" />
          Back to Portfolio
        </Link>
      </nav>
      <main className="mx-auto max-w-4xl px-5 pt-16 pb-32 sm:px-10">
        <h1 className="text-4xl font-bold">Aqualogica Case Study</h1>
        <p className="mt-4 text-muted-foreground">Detailed coding coming next...</p>
      </main>
    </div>
  );
}