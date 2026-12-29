# Contributing

Orbital Resonance is a public build. Drawings, measurements, firmware, and disagreements with the energy budget are all welcome.

## Before you change a number

Read [docs/ASSUMPTIONS.md](docs/ASSUMPTIONS.md). If a pull request changes a dimension, a mass, a power figure, or the expected runtime, include the measurement or the formula. “It should run for years” is not a formula.

Do not describe the sculpture as perpetual motion, over-unity, or a home power source. Those claims do not match the physics this project is willing to stand behind. A pull request that adds them will be turned down.

## Ways to help

- Take a task in [docs/ROADMAP.md](docs/ROADMAP.md) and open an issue before you build, so two people do not cut the same ring.
- Bench-test one coil, one rail sample, or one pivot, and post the readings.
- Improve the controller’s sleep current or the timing log.
- Correct the geometry where a drawing does not match the text.

## Issues

Say which stage you are working on (desktop, 700 mm, or 2 m) and what you measured or what you want to measure. Photos of a setup are useful. A video of a ball that stops is useful too.

## Code

The firmware is meant to be flashed and watched on a serial log. Keep board-specific sleep code behind a clear comment, and do not hide a USB-powered bench board as if it were the microamp controller.

`python tools/energy_budget.py --self-test` should pass.

## License

Contributions are under [CC0](LICENSE), the same as the rest of the repository. You give the work to the public domain to the extent the law allows. Do not send material you are not free to dedicate.
