#!/usr/bin/env python3
import argparse, json, math

PHI = 1.618
G0 = 9.80665

def geometry(thrust_N, pc_bar, cf=1.425, cstar=1780.0, isp=258.2):
    pc_pa = pc_bar * 1e5
    mdot = thrust_N / (isp * G0)
    At = mdot * cstar / pc_pa
    Dt = math.sqrt(4 * At / math.pi) * 1000
    Dc = Dt * PHI
    De = Dt * (PHI ** 1.35)
    Lc = Dc * PHI
    return {
        "thrust_N": thrust_N, "pc_bar": pc_bar, "cf": cf,
        "cstar_m_s": cstar, "isp_s": isp,
        "mdot_kg_s": round(mdot, 4), "At_mm2": round(At * 1e6, 2),
        "Dt_mm": round(Dt, 3), "Dc_mm": round(Dc, 3),
        "De_mm": round(De, 3), "Lc_mm": round(Lc, 3),
        "expansion_ratio": round((De / Dt) ** 2, 3)
    }

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--thrust", type=float, default=1000.0)
    ap.add_argument("--pc", type=float, default=25.0)
    args = ap.parse_args()
    print(json.dumps(geometry(args.thrust, args.pc), indent=2, ensure_ascii=False))
