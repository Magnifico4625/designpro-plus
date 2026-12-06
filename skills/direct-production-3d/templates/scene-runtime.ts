import * as THREE from "three";

export interface OwnedScene {
  host: HTMLElement;
  canvas: HTMLCanvasElement;
  scene: THREE.Scene;
  camera: THREE.PerspectiveCamera;
  update: (delta: number, elapsed: number) => void;
  fallback: (reason: string) => void;
  maxDpr: number;
  maxPixels: number;
}

export function createOwnedScene(options: OwnedScene) {
  const renderer = new THREE.WebGLRenderer({
    canvas: options.canvas,
    antialias: true,
    alpha: true,
    powerPreference: "default",
  });
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  const clock = new THREE.Clock(false);
  let running = false;
  let disposed = false;

  const render = () => renderer.render(options.scene, options.camera);
  const frame = () => {
    if (!running || disposed) return;
    const delta = Math.min(clock.getDelta(), .05);
    options.update(delta, clock.elapsedTime);
    render();
  };
  const resize = () => {
    const width = Math.max(1, options.host.clientWidth);
    const height = Math.max(1, options.host.clientHeight);
    const pixelCeiling = Math.sqrt(options.maxPixels / (width * height));
    renderer.setPixelRatio(Math.min(devicePixelRatio, options.maxDpr, pixelCeiling));
    renderer.setSize(width, height, false);
    options.camera.aspect = width / height;
    options.camera.updateProjectionMatrix();
    render();
  };
  const pause = () => {
    running = false;
    renderer.setAnimationLoop(null);
    clock.stop();
  };
  const resume = () => {
    if (disposed || running) return;
    running = true;
    clock.start();
    renderer.setAnimationLoop(frame);
  };
  const onVisibility = () => document.hidden ? pause() : resume();
  const onLoss = (event: Event) => {
    event.preventDefault();
    pause();
    options.fallback("webgl-context-lost");
  };
  const resizeObserver = new ResizeObserver(resize);
  resizeObserver.observe(options.host);
  document.addEventListener("visibilitychange", onVisibility);
  options.canvas.addEventListener("webglcontextlost", onLoss);
  resize();

  return {
    renderer,
    resume,
    pause,
    render,
    dispose() {
      if (disposed) return;
      disposed = true;
      pause();
      resizeObserver.disconnect();
      document.removeEventListener("visibilitychange", onVisibility);
      options.canvas.removeEventListener("webglcontextlost", onLoss);
      renderer.dispose();
    },
  };
}
