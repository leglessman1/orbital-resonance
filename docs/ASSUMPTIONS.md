# Assumptions

Numbers in this repository are either geometry we chose or estimates from the December 2026 design conversation. Estimates are not measurements. When a prototype produces a real number, replace the estimate and say how it was measured.

## Chosen geometry

- Ball-path diameter: 2.0 m. “About 2 m across” was the scale recommended for the least attention. The practical band discussed was 1.5–2.5 m. Past about 3 m, structure and floor loading get worse faster than the energy margin gets better.
- Ball mass: 10 kg. That is inside the 8–15 kg band.
- Solid-steel density: 7850 kg/m³. A 10 kg sphere is then about 134 mm in diameter. An 80–120 mm solid steel ball is about 2–7 kg, so the earlier “80–120 mm and 8–15 kg” pair cannot both be solid steel. Mass is the figure that matters for energy. Diameter follows from mass and material.
- Speed used in the budget: 0.5 m/s along the path. On a 2 m path that is one lap about every 12.6 s. The 4–5 s lap in the conversation belongs to the 700 mm track, whose circumference is about 2.2 m.
- Pendulum length: 1.2 m, inside the 1.0–1.4 m band.
- Three stations, 120° apart.
- Start energy: a few joules. Kinetic energy of a 10 kg ball at 0.5 m/s is 1.25 J, before the pendulums are moving.

## Estimates that must be measured

| Estimate | Value used so far | Why it is not a result |
|---|---|---|
| Rolling-resistance coefficient, polished steel on a hard smooth rail | 0.0008–0.002, budget default 0.001 | Depends on finish, dust, load, and whether the contact is rolling or sliding in a groove |
| Rolling loss at the design point | about 49 mW at Crr 0.001 | Formula result, not a bench test. Pivot friction, air, and magnetic drag are extra |
| Indoor vibration harvest | 20–80 mW average | Order-of-magnitude guess for three large tip magnets and a sprung base. Floor vibration is often only microwatts to a few milliwatts per harvester |
| End-to-end electrical efficiency | 30–60% kept, budget default 50% | Rectifiers, coil resistance, and MOSFET drops |
| Controller average draw | under 1 mW if it sleeps | True only for a low-power part that actually sleeps. An Uno on USB does not meet this |
| Unattended life | “about 2 years” up to “a decade” | That sentence assumed a power surplus. Wear of pivots and the track is a separate limit, and neither has been tested |

## What the physics does fix

- The starting push is not the energy that would run the sculpture for years. A coast with assists disabled lasts until the kinetic energy is gone: on the order of a minute at the design point.
- Magnets and levers only rearrange energy that is already in the moving parts, and they lose some at every step.
- Harvested electricity over a long run, if the harvest power is real, comes from the building’s vibration, not from the first push.
- At 20–80 mW, two years of harvest is a few megajoules. A US home uses on the order of 10,000 kWh a year, which is tens of gigajoules. The gap is about four orders of magnitude. Scaling the ball does not close it.
- Anything the sculpture can run besides itself is in the microwatt to low-milliwatt class. The chosen build puts that energy back into the assist pulses instead.

## What a measurement issue should include

- The setup (mass, speed, gap, room, instrument).
- The raw reading and the unit.
- The formula that turns the reading into Crr, milliwatts, or lap time.
- What you think the number replaces in this file.
