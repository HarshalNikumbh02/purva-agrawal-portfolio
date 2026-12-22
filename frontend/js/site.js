// Small, optional enhancements. Every page works without this file.
const calm = matchMedia("(prefers-reduced-motion: reduce)");

// Size tag on project frames shows the frame's real size on this screen
for (const frame of document.querySelectorAll("[data-frame]")) {
  const tag = frame.querySelector("[data-size]");
  new ResizeObserver(([entry]) => {
    const { width, height } = entry.contentRect;
    tag.textContent = `${Math.round(width)} × ${Math.round(height)}`;
  }).observe(frame);
}

// Covers draw in once as they enter the screen, one after another
if (!calm.matches && "IntersectionObserver" in window) {
  const seen = new IntersectionObserver((entries) => {
    entries.filter((e) => e.isIntersecting).forEach((e, i) => {
      e.target.style.setProperty("transition-delay", `${i * 90}ms`);
      e.target.classList.add("is-in");
      seen.unobserve(e.target);
    });
  }, { rootMargin: "0px 0px -8% 0px" });
  for (const tile of document.querySelectorAll(".tile")) {
    if (tile.getBoundingClientRect().top > innerHeight) { tile.classList.add("reveal"); seen.observe(tile); }
  }
}

// Case study: mark the section being read
const links = new Map([...document.querySelectorAll(".toc a")].map((a) => [a.hash.slice(1), a]));
if (links.size) {
  const spy = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) {
      links.forEach((a) => { a.classList.remove("is-active"); a.removeAttribute("aria-current"); });
      const link = links.get(e.target.id);
      link?.classList.add("is-active"); link?.setAttribute("aria-current", "location");
    }
  }, { rootMargin: "-20% 0px -65% 0px" });
  document.querySelectorAll(".case-section[id]").forEach((s) => spy.observe(s));
}

// Before and after
for (const box of document.querySelectorAll("[data-compare]")) {
  const range = box.querySelector("input");
  range.addEventListener("input", () => box.style.setProperty("--x", `${range.value}%`));
}

// Enlarge images
const lightbox = document.querySelector(".lightbox");
if (lightbox?.showModal) {
  const [image, caption] = [lightbox.querySelector("img"), lightbox.querySelector("p")];
  document.addEventListener("click", (event) => {
    const link = event.target.closest("[data-zoom]");
    if (!link || event.metaKey || event.ctrlKey) return;
    event.preventDefault();
    image.src = link.href;
    image.alt = link.querySelector("img").alt;
    caption.textContent = link.parentElement.querySelector("figcaption")?.textContent ?? "";
    const small = link.querySelector("img");
    lightbox.classList.toggle("is-wide", small.naturalWidth > small.naturalHeight * 1.3);
    lightbox.showModal();
    lightbox.scrollLeft = 0;
  });
  lightbox.addEventListener("click", (e) => { if (e.target === lightbox || e.target.closest("button")) lightbox.close(); });
}

// Move focus to the result of a form submission, after the browser has finished jumping to #form
const result = document.querySelector("[data-focus]");
if (result) addEventListener("load", () => setTimeout(() => result.focus({ preventScroll: true }), 60), { once: true });

// The 3D hero loads only where it will run well; everyone else keeps the still image
const stack = document.querySelector("[data-stack]");
if (stack) {
  const roomy = matchMedia("(min-width: 62em) and (hover: hover)").matches;
  const saving = navigator.connection?.saveData;
  const strong = (navigator.deviceMemory ?? 8) >= 4 && (navigator.hardwareConcurrency ?? 4) >= 2;
  const canvas = document.createElement("canvas");
  if (roomy && strong && !saving && canvas.getContext("webgl2")) {
    const start = () => import(stack.dataset.src).then((m) => m.mount(stack, calm)).catch(() => {});
    const whenIdle = () => ("requestIdleCallback" in window ? requestIdleCallback(start, { timeout: 1500 }) : setTimeout(start, 300));
    document.readyState === "complete" ? whenIdle() : addEventListener("load", whenIdle, { once: true });
  }
}
