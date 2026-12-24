import { useFrame } from "@react-three/fiber";
import { InspectorFlashBridge } from "./InspectorFlashBridge";
export function useAssemblyFlash(bridge: InspectorFlashBridge): void { useFrame(() => { bridge.tick(Date.now()); }); }
