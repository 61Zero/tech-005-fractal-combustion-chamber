#!/usr/bin/env python3
import json, math

G0 = 9.80665

def calc_injectors(name, F_N, Pc_Pa=2.5e6, Isp_s=240.0, OF=1.8, sectors=6, dP_frac=0.20):
    m_dot = F_N / (Isp_s * G0)
    m_fuel = m_dot / (1.0 + OF)
    m_ox = m_dot - m_fuel
    dP = Pc_Pa * dP_frac
    P_inj = Pc_Pa + dP
    Cd = 0.70

    # Этанол 95% (rho=750)
    v_fuel = Cd * math.sqrt(2.0 * dP / 750.0)
    d_fuel_mm = math.sqrt(4.0 * (m_fuel / sectors) / (750.0 * v_fuel) / math.pi) * 1000.0

    # Газ O2 (gamma=1.4, R=259.8, T=300K)
    gamma, R, T = 1.4, 259.8, 300.0
    pr = Pc_Pa / P_inj
    v_ox = Cd * math.sqrt(2.0 * gamma / (gamma - 1.0) * R * T * (1.0 - pr ** ((gamma - 1.0) / gamma)))
    rho_ox_t = (P_inj / (R * T)) * (pr ** (1.0 / gamma))
    d_ox_mm = math.sqrt(4.0 * (m_ox / (sectors * 2)) / (rho_ox_t * v_ox) / math.pi) * 1000.0

    return {
        "name": name, "F_N": F_N, "Isp_s": Isp_s,
        "m_dot_kg_s": round(m_dot, 4), "dP_bar": round(dP / 1e5, 2),
        "fuel_orifices": sectors, "fuel_d_mm": round(d_fuel_mm, 3), "fuel_v_m_s": round(v_fuel, 1),
        "ox_orifices": sectors * 2, "ox_d_mm": round(d_ox_mm, 3), "ox_v_m_s": round(v_ox, 1)
    }

if __name__ == "__main__":
    out = [calc_injectors("FRKS-250_stand", 250.0), calc_injectors("FRKS-1000", 1000.0, dP_frac=0.28)]
    print(json.dumps(out, indent=2, ensure_ascii=False))
