import { AdaptiveDpr, PerformanceMonitor } from "@react-three/drei";
import { Canvas } from "@react-three/fiber";
import { Suspense, useState } from "react";

type Tier = "low-power" | "mainstream-mobile" | "flagship-desktop";

export function ProductionSceneCanvas({ children }: React.PropsWithChildren) {
  const [tier, setTier] = useState<Tier>("mainstream-mobile");
  return (
    <Canvas
      frameloop="demand"
      dpr={tier === "flagship-desktop" ? [1, 2] : [.75, 1.5]}
      gl={{ antialias: true, alpha: true, powerPreference: "default" }}
      fallback={<div data-semantic-fallback>Interactive view unavailable.</div>}
    >
      <PerformanceMonitor
        flipflops={2}
        onIncline={() => setTier("flagship-desktop")}
        onDecline={() => setTier("low-power")}
        onFallback={() => setTier("low-power")}
      >
        <AdaptiveDpr pixelated={tier === "low-power"} />
        <Suspense fallback={null}>{children}</Suspense>
      </PerformanceMonitor>
    </Canvas>
  );
}
