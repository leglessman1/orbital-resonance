# Roadmap

The full-size ring is a later step. Each stage should leave a measurement behind it.

## 1. Desktop prototype

Track diameter 200 mm. Ball 20–30 mm. Three short pendulums, tip magnets, fixed coils, one shared capacitor, and the firmware timing loop.

Done when someone has published:

- rolling-resistance coefficient of that ball on that rail
- open-circuit voltage and average power of one coil at a stated gap and tip speed
- a lap-time log from the controller

## 2. Mid-size ring

About 700 mm path diameter and a ball near 1 kg. This is the scale in the first pass of the design conversation. Use it to test lever timing, the track magnet, and whether a micro-tilt is cheaper than a pull coil.

## 3. Two-metre machine

10 kg ball, pendulums hung at the rim, sprung base, clear cover fixed to the platform. Assist pulses spend the whole reserve on the ball. No decorative loads.

Done when a builder posts capacitor voltage and lap time over a long run, in a described room, with harvest and loss separated.

## 4. Watching it

A mains-powered or PoE camera pointed at a machine that is actually running. The camera is not on the sculpture’s power budget. A public stream is up to the person who built that copy.

## Open tasks

- CAD for the 200 mm station: pivot, tip magnet, coil bracket, groove.
- A repeatable Crr rig (incline coast or instrumented level coast).
- Coil-turn and gap experiment, air-core versus ferrite, with drag accounted for.
- Firmware sleep current on a real Cortex-M0+ board.
- Spring rate and added mass for a base that moves a few millimetres and stays level.
- Cover mounting that does not short the springs to the floor.
- A parts list with supplier links and mass, kept in a pull request so it can rot in public rather than in a private note.

Claiming a multi-year run, or any electrical output above the measured harvest, waits on stage 3 data.
