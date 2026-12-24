#!/usr/bin/env python3
import json, math

G0 = 9.80665

def cluster(name, n, F_N, OD_mm, De_mm, gap_mm=15.0, cant_deg=5.0, m_ch_kg=8.0, m_man_kg=15.0):
    chord_m = (OD_mm + gap_mm) / 1000.0
    R_m = chord_m / (2.0 * math.sin(math.pi / n))
    pos = [
        (round(R_m * 1000.0 * math.cos(2.0 * math.pi * i / n), 2),
         round(R_m * 1000.0 * math.sin(2.0 * math.pi * i / n), 2))
        for i in range(n)
    ]
    F_tot = n * F_N
    m_tot = n * m_ch_kg + m_man_kg + 4.0
    roll_Nm = n * F_N * math.sin(math.radians(cant_deg)) * R_m
    merge_mm = ((chord_m - De_mm / 1000.0) / (2.0 * math.tan(math.radians(15.0)))) * 1000.0
    return {
        "name": name, "n_chambers": n, "total_thrust_N": F_tot,
        "pitch_diameter_mm": round(R_m * 2000.0, 1), "cant_angle_deg": cant_deg,
        "total_mass_kg": m_tot, "T_W_ratio": round(F_tot / (m_tot * G0), 2),
        "roll_moment_Nm": round(roll_Nm, 2), "plume_merge_mm": round(merge_mm, 1),
        "positions_mm": pos
    }

if __name__ == "__main__":
    presets = [
        cluster("FRKS-250x6_cant5", 6, 250.0, 35.0, 18.10, gap_mm=15.0, cant_deg=5.0),
        cluster("FRKS-1000x6_cant5", 6, 1000.0, 50.0, 36.20, gap_mm=20.0, cant_deg=5.0, m_ch_kg=20.0, m_man_kg=30.0)
    ]
    print(json.dumps(presets, indent=2, ensure_ascii=False))
