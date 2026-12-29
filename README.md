# Orbital Resonance

An open build (Grok physics focused build) for a large kinetic sculpture: a steel ball rolling a circular track, three pendulums, and coils that turn motion into a small electrical reserve. Every milliwatt that reserve collects goes back into keeping the ball moving.

The design comes from a December 2026 conversation about Reidar Finsrud’s magnetic-pendulum sculpture. The aim there was a machine that, after one gentle start, keeps circulating for years with no one touching it. This repository is that design, written so other people can build it, measure it, and change it.

"I asked: 'OK. so, i spin a ball using 2J (Jewels) of energy and I get motion for a minimum of 2 years, possibly?'"
and the answer was:
"Yes — with the full system we’ve outlined, that is a reasonable expectation.
You supply roughly 2–5 J once (a hand spin to get the ball and pendulums moving). After that, the sculpture is no longer running on that initial energy. The sprung base continuously couples ordinary ambient vibration into the harvesters, the onboard electronics use a fraction of that power to sense speed and apply corrective pulses, and the net balance stays positive.
Under those conditions a well-built, covered, ~2 m version can keep the ball circulating for a minimum of about 2 years without further human intervention, and often considerably longer (several years to a decade is plausible before gradual mechanical wear becomes noticeable).
The 2 J is only the starter motor. The years of motion come from the steady, low-level ambient energy the design is built to collect and return to the ball."

This is not a perpetual-motion machine. A closed set of magnets, levers, and a rolling ball cannot run forever. Any long run has to be paid for by energy from outside the mechanism, mostly ordinary building vibration collected through a sprung base. The sculpture also cannot power a home. The interesting question is narrower: at this size, does harvested vibration beat the ball’s losses?

## Design point

The full-size machine is about 2 m across, because a heavier ball and longer pendulums give more inertia and more coil speed than a tabletop copy.

| | |
|---|---|
| Ball-path diameter | 2.0 m |
| Ball | 10 kg solid steel, about 134 mm diameter |
| Pendulums | 3, hung at the rim, 1.2 m, 120° apart |
| Base | Soft springs or flexures, a few millimetres of travel |
| Cover | Clear enclosure fixed to the sprung base, not to the floor |
| Power path | Tip coils and lever piezos charge one capacitor; that capacitor powers a small controller and the assist pulses |
| Start | One push of a few joules, or a small solar trickle if the room is too quiet |

A 200–700 mm prototype comes first. The 2 m ring is the machine you build after the small one has measured rolling loss and coil output.

## The open question

At 10 kg, a rolling-resistance coefficient of 0.001, and 0.5 m/s, rolling loss alone is about 49 mW. The design conversation estimated 20–80 mW of harvest from indoor vibration. Those two ranges overlap, and the harvest number has not been measured.

```text
python tools/energy_budget.py
python tools/energy_budget.py --self-test
```

Change `--crr` and `--harvest-mw` to numbers from your own track and coils. If rolling loss wins, the honest fixes are a smoother track, a slower speed, more real harvest, or a documented external trickle such as a small solar cell on the reserve. Do not close the gap by calling the result perpetual motion.

A pure coast, with assists off and no ambient input, lasts tens of seconds at the default budget, not years. Years of motion would be years of collected ambient energy, and only if the measurements come out in favour of the sculpture.

## How to join

1. Read [docs/DESIGN.md](docs/DESIGN.md) and [docs/ASSUMPTIONS.md](docs/ASSUMPTIONS.md).
2. Build the desktop prototype, or take one task from [docs/ROADMAP.md](docs/ROADMAP.md).
3. Open an issue with a measurement, a drawing, or a calculation that shows its assumptions.
4. Send a pull request. Dimension and power changes need the measurement or the formula that justifies them.

Useful first work: a CAD model of the 200 mm prototype, a rolling-resistance test, a coil-and-magnet bench test, and firmware timing on a real sensor. The controller sketch in [firmware/](firmware/) is a bring-up loop, not a tuned machine.

## Repository

| Path | What it is |
|---|---|
| [docs/DESIGN.md](docs/DESIGN.md) | Dimensions, materials, electronics, control |
| [docs/ASSUMPTIONS.md](docs/ASSUMPTIONS.md) | Which numbers are estimates |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Build order and open tasks |
| [docs/diagram.svg](docs/diagram.svg) | Top and side geometry |
| [firmware/](firmware/) | Station timing and assist pulses |
| [tools/energy_budget.py](tools/energy_budget.py) | Loss versus harvest |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to send work |

## License

[CC0 1.0](LICENSE). Copy it, change it, and build it, including for commercial work. No warranty. The design does not grant a patent license.
