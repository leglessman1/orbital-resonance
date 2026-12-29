# Design

Orbital Resonance is a circular ball track with three pendulums. The pendulums harvest a little electricity from their own motion and from building vibration. A controller spends that electricity on short forward pulls, or on a tiny tilt of the rail, whenever the ball slows down.

The full-size target is a 2 m ball path. Build the 200 mm prototype in [ROADMAP.md](ROADMAP.md) before cutting the large ring.

![Top and side geometry](diagram.svg)

## Geometry

The pendulums hang at the rim. A pendulum pivoted on the centre column cannot reach a track whose radius is 1 m and also put its fastest point down at a base coil. Each station has its own pivot just inside the rail.

| Part | Full size | 200 mm prototype |
|---|---|---|
| Ball-path diameter | 2000 mm | 200 mm |
| Ball | 10 kg, ~134 mm chrome steel | 20–30 mm, 30–100 g |
| Pivot radius | ~850 mm from centre | scale with the track |
| Pivot height above the base plate | ~1300 mm | ~180 mm |
| Pendulum length, pivot to tip magnet | 1200 mm | 120–180 mm |
| Track magnet | on the arm, a short way below the pivot, facing the ball | same arrangement |
| Tip magnet | bottom of the arm, poles toward the coil | 10 mm class neodymium |
| Coil gap | 2–5 mm, adjustable | 1–2 mm, adjustable |
| Base travel | a few millimetres, mostly vertical | as soft as the track can stay level |
| Enclosure | clear cover on the sprung platform | optional dust cover |

The rail is level on average. A micro-tilt assist, if used, is a brief slope of a few hundred micrometres to about 1 mm across one sector, then it returns.

The track section is a shallow round groove or a mild V, wide enough that the ball cannot climb out, and smooth enough that the contact stays rolling. Hard aluminum or hardened steel are both worth testing. Report the rolling-resistance coefficient, not only the material name.

## Mechanical parts

- **Ball.** Polished chrome-steel bearing ball at the prototype scale. At full size, a 10 kg sphere (about 134 mm if it is solid steel at 7850 kg/m³). A hollow or stainless ball is allowed if the mass stays in the 8–15 kg band and the surface is hard and smooth.
- **Rail.** One closed ring, or segments with joints ground flush. Joints are a likely source of extra loss. The average plane is level to much better than a millimetre across the diameter.
- **Frame.** Stiff enough that magnet gaps do not wander as the pendulums swing. The frame, rail, and enclosure all sit on the sprung base so they move together.
- **Pendulum pivots.** Ball bearings or flexures. Flexures avoid grease and are the better long-run choice if they survive the load. The tip mass is adjustable so the swing period can be tuned against the time the ball takes between stations.
- **Track magnet.** A permanent magnet that pulls the steel ball on the way in and is timed, by a lever or by the swing itself, so it does not drag as hard on the way out. This is the Finsrud-style interaction. It does not add energy. It only shapes when the magnetic force acts.
- **Tip magnet.** Neodymium on the lower end, rigid and as light as the flux requirement allows. N52, on the order of 20–30 mm diameter and 10–20 mm thick at full size, is a starting size, not a required part. Extra tip mass lengthens the period.
- **Coils.** Fixed to the base under each tip. Magnet wire, hundreds to a couple of thousand turns. Air-core damps the swing less. An iron or ferrite core raises voltage and also raises drag. Leave the gap on a slotted bracket.
- **Levers.** Optional blade springs the ball presses as it passes. Piezo patches on those springs are the second harvest path. They are smaller than the tip coils.
- **Base.** Soft springs or a flexure stage, constrained so the rail does not rock into a permanent hill. Tune the sprung mass near the building’s low-frequency vibration, or near the pendulum frequency, and add a little damping so it does not ring. Travel stays in the millimetres.
- **Cover.** Glass or acrylic, sealed or filtered, attached to the moving platform. It keeps dust off the rail. It must not be bolted to the floor, or the base can no longer follow the building. Air drag inside a roomy cover is negligible at 0.5 m/s.
- **Eccentric motor.** Not part of the primary design. A vibration motor spends the same milliwatts the assists need. If someone tests one, it is a backup nudge, switched on only when the reserve is high.

## Electronics

All harvest shares one storage capacitor. The controller is the only continuous electrical load. Everything else it spends is an assist pulse.

```text
tip coil ── bridge ── diode ─┐
tip coil ── bridge ── diode ─┼── storage capacitor ── sense divider ── ADC
tip coil ── bridge ── diode ─┤         │
piezo ──── rectifier ─ diode ─┘         ├── low-power MCU
                                        └── MOSFET drivers ── assist coils or tilt actuator

station sensors ── interrupts ── MCU
```

- Rectify each coil with a Schottky bridge, or a synchronous rectifier if a builder wants to fight the diode drop. Diode-OR the channels onto the capacitor so one coil cannot back-feed another.
- The reserve should hold a few joules, enough for several pulses, so a slow lap can be helped before the next swing has refilled the capacitor. A small supercapacitor or a low-ESR capacitor bank is the right class of part. A battery is optional and must be called out as storage, not as harvested energy.
- Sense capacitor voltage with a divider into the ADC. If the rail is near the minimum the controller needs, do not fire a pulse.
- Station sensors: a Hall switch, an optical interrupter, or the voltage already induced when the ball passes a coil. Three of them, one per station, is enough to measure the sector time.
- Assist: a short pulse into an electromagnet ahead of the ball, or a voice-coil / solenoid that dips the next sector of the rail. The conversation’s preferred assist is the forward electromagnetic pull, because the force lands on the ball at the moment it is useful. Tilt is the second choice. Vibration of the whole frame is the least efficient.
- The controller target is a Cortex-M0+ class part that sleeps at microamps and wakes on a sensor interrupt. Budget well under 1 mW average. The sketch in `firmware/` runs on ordinary Arduino boards for bench timing and does not meet that sleep budget.
- No status LED in the default build. A LED is allowed only in a debug build, and the energy budget should count it.

An off-board webcam, if a builder wants people to watch a finished machine, runs from mains or PoE. The sculpture does not have the power to run a camera.

## Control

Time is kept from station to station. The ball’s mechanical timescale is seconds per sector. Electronics can react in milliseconds. That is fast enough. There is no need for a microsecond correction, and a lossless instant return of energy is not available.

1. On each station interrupt, record the time since the previous station.
2. Compare that interval with the recent average, or with a set target.
3. If the interval is longer than the target by the slow fraction, and the capacitor is above the reserve floor, pulse the assist for that sector.
4. If the capacitor is only just above the floor, use a shorter pulse or skip it. The controller must stay alive.
5. If no station arrives before the stall timeout, the ball has stopped or the sensor missed. One stronger pulse is allowed only when the reserve can afford it. After that, wait. Milliwatts stored over a minute can add up to a joule, but breaking a heavy ball free of static friction may still take a hand or a documented external trickle.
6. The permanent-magnet swing can be shaped so a slower ball gets a longer pull with no electronic delay. That mechanical shaping is worth tuning. It still does not create energy.

Pseudocode matching the firmware:

```text
on station(i):
    dt = now - last
    last = now
    if dt > target_dt * (1 + slow_fraction) and vcap > v_reserve:
        pulse(assist[i], pulse_ms)
    update target from a short rolling average of dt
```

Targets, pulse width, and voltage floors are constants at the top of the sketch because they have to be tuned on hardware.

## Start

Give the ball about 0.5 m/s and a small swing on the pendulums. For a 10 kg ball that kinetic energy is 1.25 J, plus whatever the pendulums take, so the practical start is a few joules: a light push.

After that, the sculpture either receives enough ambient power to replace its losses or it slows down. A quiet, stiff floor may not be enough. A small solar cell into the same capacitor is an allowed, labeled external input for a dead room or for the first charge. It is not part of the harvested-vibration claim.

## What to expect

Do not expect the starting push to last for years. See [ASSUMPTIONS.md](ASSUMPTIONS.md).

If a measured harvest, after efficiency, stays above measured losses, speed can be regulated and the limit becomes wear: pivots, rail surface, magnet aging, capacitor aging, and the cover seal. Those are multi-year mechanical questions only after the power balance is real.

If measured losses win, publish the numbers. A shorter run with an honest solar trickle is a successful sculpture. A claim that the books balance when the measurements do not is not.

## Safety

A 10 kg steel sphere on a 2 m ring can leave the rail if a joint is proud, the tilt sticks, or the cover is open. Contain the ball. Keep fingers off the gap between a neodymium tip magnet and an iron core. The assist coils are low-voltage pulses, but the capacitor can store a few joules and should be discharged before anyone works on the wiring.
