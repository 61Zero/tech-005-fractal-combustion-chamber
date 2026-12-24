#!/usr/bin/env python3
import cadquery as cq

# Параметры стендового прототипа ФРКС-250 (Золотое сечение, мм)
rc, rt, re = 15.29 / 2.0, 9.45 / 2.0, 18.10 / 2.0
lc, lconv, ldiv = 24.75, 5.05, 16.10
lt, ltot = lc + lconv, lc + lconv + ldiv
wc, wn = 3.5, 2.0

def build_frks250():
    inner = (
        cq.Workplane("XZ").moveTo(0, 0).lineTo(rc, 0).lineTo(rc, lc)
        .lineTo(rt, lt).lineTo(re, ltot).lineTo(0, ltot).close()
        .revolve(360, (0, 0, 0), (0, 0, 1))
    )
    outer = (
        cq.Workplane("XZ").moveTo(0, 0).lineTo(rc + wc, 0).lineTo(rc + wc, lc)
        .lineTo(rt + wc, lt).lineTo(re + wn, ltot).lineTo(0, ltot).close()
        .revolve(360, (0, 0, 0), (0, 0, 1))
    )
    wall = outer.cut(inner)
    # 6 осевых каналов охлаждения 1.5x1.5 мм
    for i in range(6):
        slot = (
            cq.Workplane("XY").box(3.0, 1.5, lc - 4.0, centered=(True, True, False))
            .translate((rc + wc - 0.75, 0, 2.0))
            .rotate((0, 0, 0), (0, 0, 1), i * 60.0)
        )
        wall = wall.cut(slot)
    return wall

if __name__ == "__main__":
    model = build_frks250()
    cq.exporters.export(model, "frks250_chamber.step")
    cq.exporters.export(model, "frks250_chamber.stl")
    print("Exported: frks250_chamber.step & .stl")
