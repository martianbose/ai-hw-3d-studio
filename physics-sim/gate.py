def evaluate_spec(spec: dict) -> dict:
    env = spec.get("envelope", {})
    wl = spec.get("workload", {})
    power_w = sum(float(v) for v in wl.values())
    area_m2 = float(env.get("case_area_cm2", 1.0)) / 10000.0
    htc = float(env.get("heat_transfer_coeff_w_m2k", 1.0))
    r_jc = float(env.get("thermal_resistance_jc_c_w", 0.0))
    amb = float(env.get("ambient_c", 25.0))
    est_j = amb + power_w * (r_jc + 1.0 / max(area_m2 * htc, 1e-6))
    max_j = float(env.get("max_junction_c", 100.0))
    mech = spec.get("mechanics", {})
    bom = spec.get("bom", {})
    rf = spec.get("rf", {})
    checks = {
        "spec_consistency": bool(spec.get("id")),
        "thermal_steady": est_j <= max_j,
        "battery": float(env.get("battery_wh", 0.0)) > 0,
        "mass": float(mech.get("mass_g", 0.0)) <= float(mech.get("max_mass_g", 1e9)),
        "rf_ble": float(rf.get("ble_margin_db", 0.0)) >= float(rf.get("min_link_margin_db", 0.0)),
        "rf_wifi": float(rf.get("wifi_margin_db", 0.0)) >= float(rf.get("min_link_margin_db", 0.0)),
        "bom": float(bom.get("unit_cost_usd", 0.0)) <= float(bom.get("max_unit_cost_usd", 1e9)),
    }
    return {"id": spec.get("id"), "est_junction_c": round(est_j, 1), "checks": checks, "passed": all(checks.values())}
