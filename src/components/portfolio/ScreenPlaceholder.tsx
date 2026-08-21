export function ScreenPlaceholder({
  src,
  label,
  className = "",
}: {
  src: string;
  label: string;
  className?: string;
}) {
  return (
    <figure
      className={`shadow-screen relative mx-auto w-full overflow-hidden rounded-2xl border border-border bg-card p-2 ${className}`}
    >
      <img
        src={src}
        alt={`${label} screen from the Aqualogica × KwikPass case study`}
        loading="lazy"
        className="w-full rounded-xl bg-secondary object-cover object-top"
      />
      <figcaption className="sr-only">{label} screenshot</figcaption>
    </figure>
  );
}
