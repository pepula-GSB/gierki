#!/usr/bin/env python3
"""Synthesises original cries (13379 Hz, 8-bit mono) into assets/species/<id>/cry.wav"""
import pathlib
import wave
import numpy as np

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "species"
SR = 13379
# length s, start Hz, end Hz, FM ratio, FM depth, noise amount, tremolo Hz
CRIES = {"mossib": (.55, 720, 430, 1.5, 2.0, .18, 26), "bryolith": (1.05, 210, 95, 1.41, 4.5, .28, 17), "tarbble": (.80, 170, 330, .5, 3.5, .22, 11)}


def main():
    rng = np.random.default_rng(3)
    for name, (dur, f0, f1, ratio, depth, noise, trem) in CRIES.items():
        t = np.arange(int(SR * dur)) / SR
        u = t / dur
        ph = 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** u) / SR
        x = np.sin(ph + depth * (1 - .5 * u) * np.sin(ph * ratio))
        x += noise * np.convolve(rng.normal(size=len(t)), np.ones(4) / 2, "same")
        x *= (.75 + .25 * np.sin(2 * np.pi * trem * t)) * np.minimum(1, t / .015) * (1 - u) ** .7
        x = np.tanh(1.4 * x / np.abs(x).max())
        with wave.open(str(OUT / name / "cry.wav"), "wb") as w:
            w.setparams((1, 1, SR, 0, "NONE", "NONE"))
            w.writeframes((128 + 110 * x / np.abs(x).max()).astype(np.uint8).tobytes())


if __name__ == "__main__":
    main()
