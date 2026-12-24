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
