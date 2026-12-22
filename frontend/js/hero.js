// Four real layers of the TruePick project that visitors slide together into the finished screen.
import {
  AmbientLight, CanvasTexture, DirectionalLight, ExtrudeGeometry, Group, HemisphereLight, MathUtils, Mesh, MeshBasicMaterial,
  MeshStandardMaterial, PCFShadowMap, PerspectiveCamera, PlaneGeometry, Quaternion, Euler, Scene, Shape, SRGBColorSpace, WebGLRenderer,
} from "three";
import { gsap } from "gsap";

const W = 1.72, H = 3.39, DEPTH = 0.045;
const LAYERS = [
  { key: "flow", color: 0xcfc1e6, opacity: 0.8 },
  { key: "wireframe", color: 0xffffff, opacity: 0.9 },
  { key: "components", color: 0xe6dcef, opacity: 0.86 },
  { key: "interface", color: 0x2a2229, opacity: 1 },
];
const APART = new Quaternion().setFromEuler(new Euler(-0.9, 0.06, 0.66, "XYZ"));
const TOGETHER = new Quaternion().setFromEuler(new Euler(-0.08, -0.26, 0.02, "XYZ"));

function panelGeometry() {
  const s = new Shape(), r = 0.18, x = -W / 2, y = -H / 2;
  s.moveTo(x + r, y); s.lineTo(x + W - r, y); s.quadraticCurveTo(x + W, y, x + W, y + r);
  s.lineTo(x + W, y + H - r); s.quadraticCurveTo(x + W, y + H, x + W - r, y + H);
  s.lineTo(x + r, y + H); s.quadraticCurveTo(x, y + H, x, y + H - r);
  s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  return new ExtrudeGeometry(s, { depth: DEPTH, bevelEnabled: true, bevelSize: 0.012, bevelThickness: 0.012, bevelSegments: 3, curveSegments: 10 });
}

async function artTexture(url, anisotropy) {
  const image = new Image();
  image.src = url;
  await image.decode();
  const canvas = Object.assign(document.createElement("canvas"), { width: 664, height: 1310 });
  canvas.getContext("2d").drawImage(image, 0, 0, 664, 1310);
  const texture = new CanvasTexture(canvas);
  texture.colorSpace = SRGBColorSpace;
  texture.anisotropy = anisotropy;
  return texture;
}

export async function mount(root, calm) {
  const stage = root.querySelector(".stack__stage");
  const slider = root.querySelector("input");
  const renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: "low-power", preserveDrawingBuffer: root.hasAttribute("data-capture") });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 1.75));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = PCFShadowMap;

  const scene = new Scene();
  const camera = new PerspectiveCamera(26, 1, 0.1, 50);
  camera.position.set(0, 0, 11.6);
  scene.add(new HemisphereLight(0xffffff, 0xd9cdef, 1.5), new AmbientLight(0xffffff, 0.75));
  const sun = new DirectionalLight(0xfff4e6, 2.1);
  sun.position.set(-3.5, 6.5, 6);
  sun.castShadow = true;
  sun.shadow.mapSize.set(1024, 1024);
  sun.shadow.radius = 7;
  sun.shadow.bias = -0.0006;
  Object.assign(sun.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: 1, far: 16 });
  scene.add(sun);

  const pivot = new Group();
  scene.add(pivot);
  const slab = panelGeometry();
  const face = new PlaneGeometry(W, H);
  const textures = await Promise.all(LAYERS.map((l) => artTexture(root.dataset[l.key], renderer.capabilities.getMaxAnisotropy())));
  const panels = LAYERS.map((layer, i) => {
    const group = new Group();
    const body = new Mesh(slab, new MeshStandardMaterial({ color: layer.color, transparent: true, opacity: layer.opacity, roughness: 0.42, depthWrite: i === 3 }));
    body.castShadow = body.receiveShadow = true;
    body.renderOrder = i * 2;
    const art = new Mesh(face, new MeshBasicMaterial({ map: textures[i], transparent: true, depthWrite: false }));
    art.position.z = DEPTH + 0.018;
    art.renderOrder = i * 2 + 1;
    group.add(body, art);
    pivot.add(group);
    return { group, body, art };
  });

  const state = { t: 0, tiltX: 0, tiltY: 0 };
  const aim = { x: 0, y: 0 };
  const swing = new Quaternion(), euler = new Euler();
  let frame = 0, visible = true, last = 0;

  function draw(now = 0) {
    const seconds = now / 1000, apart = 1 - state.t;
    const gap = MathUtils.lerp(0.07, 1.0, apart);
    panels.forEach(({ group, art, body }, i) => {
      const drift = calm.matches ? 0 : Math.sin(seconds * 0.8 + i * 1.1) * 0.035 * apart;
      group.position.z = (i - 1.5) * gap + drift;
      if (i < 3) { art.material.opacity = MathUtils.smoothstep(apart, 0.05, 0.4); body.material.opacity = LAYERS[i].opacity; }
    });
    pivot.quaternion.slerpQuaternions(APART, TOGETHER, state.t);
    pivot.quaternion.premultiply(swing.setFromEuler(euler.set(state.tiltX, state.tiltY, 0)));
    pivot.position.y = MathUtils.lerp(-0.05, 0, state.t);
    pivot.scale.setScalar(MathUtils.lerp(0.97, 1.27, state.t));
    renderer.render(scene, camera);
  }

  function loop(now) {
    frame = 0;
    const dt = Math.min((now - last) / 1000, 0.1); last = now;
    state.tiltX = MathUtils.damp(state.tiltX, aim.y * 0.13, 4, dt);
    state.tiltY = MathUtils.damp(state.tiltY, aim.x * 0.2, 4, dt);
    draw(now);
    request();
  }
  // Runs only while the hero is on screen and the tab is open. With reduced motion it draws on demand.
  function request() { if (!frame && visible && !document.hidden && !calm.matches) frame = requestAnimationFrame(loop); }

  const seen = new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; if (visible) request(); });
  seen.observe(stage);
  document.addEventListener("visibilitychange", request);
  calm.addEventListener("change", () => { story?.kill(); aim.x = aim.y = state.tiltX = state.tiltY = 0; draw(); request(); });
  new ResizeObserver(() => { renderer.setSize(stage.clientWidth, stage.clientHeight, false); draw(performance.now()); }).observe(stage);
  addEventListener("pointermove", (e) => {
    if (e.pointerType !== "mouse" || !visible || calm.matches) return;
    aim.x = (e.clientX / innerWidth) * 2 - 1;
    aim.y = (e.clientY / innerHeight) * 2 - 1;
  }, { passive: true });

  const describe = (v) => (v < 10 ? "Taken apart" : v > 90 ? "The finished TruePick screen" : `${v}% assembled`);
  let story;
  slider.addEventListener("input", () => {
    story?.kill();
    const t = slider.value / 100;
    slider.setAttribute("aria-valuetext", describe(Number(slider.value)));
    if (calm.matches) { state.t = t; draw(); } else gsap.to(state, { t, duration: 0.45, ease: "power2.out", overwrite: true });
  });

  stage.append(renderer.domElement);
  renderer.setSize(stage.clientWidth, stage.clientHeight, false);
  await renderer.compileAsync(scene, camera);
  draw();
  root.classList.add("is-live");
  root.querySelector(".stack__control").hidden = false;
  root.stackApi = { state, draw };
  request();

  // One short demonstration per visit: the layers meet, then open again for the visitor to try
  let shown = true;
  try { shown = sessionStorage.getItem("stack-shown"); sessionStorage.setItem("stack-shown", "1"); } catch {}
  if (!shown && !calm.matches) {
    const sync = () => { slider.value = Math.round(state.t * 100); };
    story = gsap.timeline({ delay: 0.7, onUpdate: sync })
      .to(state, { t: 1, duration: 1.5, ease: "power3.inOut" })
      .to(state, { t: 0, duration: 1.4, ease: "power3.inOut" }, "+=1.1");
  }
}
