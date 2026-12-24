<<<<<<< HEAD
from dataclasses import dataclass

@dataclass(frozen=True)
class CapabilityNegotiation:
    abi_version: str
    device_id: str
    accepted_models: tuple[str, ...]
    fallback_route: str
    max_handoff_ms: float

class HysteresisBridgeAdapter:
    def __init__(self, evict_c=76.0, restore_c=68.0, sla_ms=80.0):
        self.evict_c = evict_c
        self.restore_c = restore_c
        self.sla_ms = sla_ms
        self.throttled = False
        self.eviction_count = 0

    def negotiate(self, abi_version, device_id):
        if not str(abi_version).startswith("0."):
            raise ValueError("Unsupported ABI")
        return CapabilityNegotiation(
            abi_version, device_id, ("vlm-7b-q4", "vad-tiny-int8"), "vad-tiny-int8+rule_router", self.sla_ms
        )

    def on_thermal_event(self, junction_c, route_latency_ms):
        if route_latency_ms > self.sla_ms:
            raise TimeoutError("SLA breached")
        if not self.throttled and junction_c >= self.evict_c:
            self.throttled = True
            self.eviction_count += 1
        elif self.throttled and junction_c <= self.restore_c:
            self.throttled = False
        route = "vad-tiny-int8+rule_router" if self.throttled else "vlm-7b-q4"
        return {"throttled": self.throttled, "route": route, "evictions": self.eviction_count}
=======
class HysteresisBridgeAdapter:
    def __init__(self):
        self.version = None
        self.product_id = None
        self.throttled = False
        self.evictions = 0
    def negotiate(self, version: str, product_id: str) -> dict:
        self.version = version
        self.product_id = product_id
        return {"negotiated": True, "version": version, "product_id": product_id}
    def on_thermal_event(self, temp_c: float, power_w: float) -> dict:
        if temp_c >= 75.0 and not self.throttled:
            self.throttled = True
            self.evictions += 1
        elif temp_c < 68.0:
            self.throttled = False
        return {"throttled": self.throttled, "evictions": self.evictions, "temp_c": temp_c, "power_w": power_w}
>>>>>>> origin/main
