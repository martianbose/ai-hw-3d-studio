export type HardwareRail = "thermal" | "battery" | "bom" | "compute" | "security";
export class InspectorFlashBridge {
  private flashes = new Map<string, { assemblyId: string; rail: HardwareRail; expiresAtMs: number }>();
  public recordRejection(r: { rail: HardwareRail; targetAssemblyId: string }, durationMs = 2400): void {
    this.flashes.set(r.targetAssemblyId, { assemblyId: r.targetAssemblyId, rail: r.rail, expiresAtMs: Date.now() + durationMs });
  }
  public tick(nowMs = Date.now()) { return [...this.flashes.values()].filter((x) => x.expiresAtMs > nowMs); }
}
