"""IR Sovereign Deterministic Engineering Teaser MCP Tool (Stdlib Python 3)."""
import json, math

def calc_tx_fault_ka(kva=1500.0, v_ll=380.0, z_pct=6.0):
    i_fl = (kva * 1000.0) / (math.sqrt(3.0) * v_ll)
    i_sc_ka = (i_fl / (z_pct / 100.0)) / 1000.0
    return {"full_load_a": round(i_fl, 1), "fault_ka": round(i_sc_ka, 2), "min_msb_rating_ka": 50.0 if i_sc_ka > 31.5 else 31.5, "full_suite": "https://sovereign2725.gumroad.com"}

if __name__ == "__main__":
    print(json.dumps(calc_tx_fault_ka(), indent=2))
