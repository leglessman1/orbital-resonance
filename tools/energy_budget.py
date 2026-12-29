"""Energy budget for the Orbital Resonance kinetic sculpture.

The defaults are the assumptions from the December 2026 design conversation.
They are not measurements. Change them. The interesting output is whether
harvest still beats rolling loss after you put in numbers you have measured.

Rolling power is Crr * mass * g * speed. That is a lower bound on mechanical
loss. Air drag, pivots, magnetic drag, and electronics sit on top of it.
"""

from __future__ import annotations

import argparse
import math
import sys

G = 9.80665
STEEL_DENSITY_KG_M3 = 7850.0
SECONDS_PER_YEAR = 365.25 * 24 * 3600


def sphere_diameter_m(mass_kg: float, density: float = STEEL_DENSITY_KG_M3) -> float:
    volume = mass_kg / density
    radius = (3.0 * volume / (4.0 * math.pi)) ** (1.0 / 3.0)
    return 2.0 * radius


def kinetic_energy_j(mass_kg: float, speed_m_s: float) -> float:
    return 0.5 * mass_kg * speed_m_s * speed_m_s


def rolling_force_n(mass_kg: float, crr: float) -> float:
    return crr * mass_kg * G


def rolling_power_w(mass_kg: float, crr: float, speed_m_s: float) -> float:
    return rolling_force_n(mass_kg, crr) * speed_m_s


def lap_time_s(track_diameter_m: float, speed_m_s: float) -> float:
    return math.pi * track_diameter_m / speed_m_s


def coast_time_s(energy_j: float, loss_w: float) -> float:
    if loss_w <= 0:
        return math.inf
    return energy_j / loss_w


def report(args: argparse.Namespace) -> str:
    ke = kinetic_energy_j(args.mass_kg, args.speed_m_s)
    roll_w = rolling_power_w(args.mass_kg, args.crr, args.speed_m_s)
    harvest_w = args.harvest_mw / 1000.0
    usable_w = harvest_w * args.harvest_efficiency
    net_w = usable_w - roll_w
    diameter_mm = sphere_diameter_m(args.mass_kg) * 1000.0
    lap = lap_time_s(args.track_diameter_m, args.speed_m_s)
    coast = coast_time_s(ke, roll_w)
    two_years = 2.0 * SECONDS_PER_YEAR
    harvest_2y_j = harvest_w * two_years

    lines = [
        "Orbital Resonance energy budget",
        "These figures follow from the inputs. They are not a runtime promise.",
        "",
        f"track diameter          {args.track_diameter_m:.2f} m",
        f"ball mass               {args.mass_kg:.2f} kg",
        f"solid-steel diameter    {diameter_mm:.0f} mm at {STEEL_DENSITY_KG_M3:.0f} kg/m^3",
        f"speed                   {args.speed_m_s:.2f} m/s",
        f"lap time                {lap:.1f} s",
        f"rolling coefficient     {args.crr:.4f}",
        f"rolling loss            {roll_w * 1000:.1f} mW",
        f"ball kinetic energy     {ke:.2f} J",
        f"coast-down, roll only   {coast:.0f} s",
        f"assumed harvest         {args.harvest_mw:.1f} mW",
        f"after efficiency {args.harvest_efficiency:.0%}   {usable_w * 1000:.1f} mW",
        f"net (harvest - roll)    {net_w * 1000:.1f} mW",
        f"harvest over 2 years    {harvest_2y_j / 1e6:.2f} MJ at the assumed harvest power",
        "",
    ]
    if net_w > 0:
        lines.append(
            "At these inputs, usable harvest exceeds rolling loss. "
            "Other losses are not in that comparison."
        )
    else:
        lines.append(
            "At these inputs, rolling loss alone exceeds usable harvest. "
            "A long unattended run needs a lower rolling coefficient, more real "
            "harvest, a slower speed, or a documented external trickle such as a "
            "small solar cell."
        )
    lines.append(
        "Ambient-vibration harvest in the tens of milliwatts is an unverified "
        "estimate from the design conversation. Measure it on the prototype."
    )
    return "\n".join(lines)


def self_test() -> None:
    assert abs(kinetic_energy_j(10.0, 0.5) - 1.25) < 1e-9
    # Crr * m * g * v = 0.001 * 10 * 9.80665 * 0.5
    assert abs(rolling_power_w(10.0, 0.001, 0.5) - 0.04903325) < 1e-9
    assert abs(lap_time_s(2.0, 0.5) - (math.pi * 4.0)) < 1e-9
    assert abs(coast_time_s(1.25, 0.04903325) - (1.25 / 0.04903325)) < 1e-6
    # 100 mm solid steel is about 4.1 kg, not 10 kg.
    assert 100 < sphere_diameter_m(10.0) * 1000 < 140
    assert sphere_diameter_m(4.1) * 1000 < 110


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mass-kg", type=float, default=10.0)
    parser.add_argument("--speed-m-s", type=float, default=0.5)
    parser.add_argument("--crr", type=float, default=0.001)
    parser.add_argument("--track-diameter-m", type=float, default=2.0)
    parser.add_argument("--harvest-mw", type=float, default=40.0)
    parser.add_argument("--harvest-efficiency", type=float, default=0.5)
    parser.add_argument("--self-test", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.self_test:
        self_test()
        print("self-test passed")
        return 0
    if args.mass_kg <= 0 or args.speed_m_s <= 0 or args.crr < 0:
        print("mass and speed must be positive; crr cannot be negative", file=sys.stderr)
        return 2
    if not 0 <= args.harvest_efficiency <= 1:
        print("harvest efficiency must be between 0 and 1", file=sys.stderr)
        return 2
    print(report(args))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
