# Controller

`orbital_resonance.ino` is the bring-up loop for three stations.

It times the gap between station sensors. If a sector takes longer than the recent pace by `SLOW_FRACTION`, and the storage capacitor is above `V_RESERVE_V`, it pulses that station’s assist output. If the capacitor is low, it skips the pulse so the controller can stay up. If no station arrives before `STALL_MS`, it may try one longer pulse, then it waits.

The sketch is written for an Arduino-style board so a builder can see lap times on serial immediately. An Uno or Nano running this sketch, powered from USB, is not the microamp controller in the design. The runtime budget in the docs applies to a sleeping Cortex-M0+ class part. Port the same decisions onto that part before anyone treats current draw as part of the energy balance.

## Wiring

| Signal | Default pin | Notes |
|---|---|---|
| Station 0, 1, 2 | D2, D3, D4 | Hall or optical, active low, interrupt on falling |
| Assist 0, 1, 2 | D5, D6, D7 | MOSFET gate. The coil supply is the storage capacitor, not the MCU pin |
| Capacitor sense | A0 | Divider sized so the ADC pin stays inside the MCU’s range |

Set `VDIV_SCALE` to the resistor divider ratio you actually build. The defaults will not match a random divider.

## Tune on the machine

`TARGET_DT_MS` starts at 4200 ms, which is one sector of a 2 m path at 0.5 m/s (a 12.6 s lap, three stations). On the 200 mm prototype the sector time is much shorter. Let it run and use the printed rolling average, or set the constant to what you measure.

Nothing in this sketch makes a stopped sculpture restart itself for years. It spends a reserve you have already collected, and only when the voltage floor allows it.
