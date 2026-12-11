"""THE 2,000-YEAR-OLD COMPUTER: the Antikythera Mechanism on a green evidence board (45 s, portrait).

One continuous camera over one tall wall, read top to bottom: the headline and the Aegean map, the wreck,
the bronze fragment with its counters, the reconstruction (Sun, Moon, eclipses), then the whole machine.
Timing comes from the supplied voice (audio/timing.json); the prints are illustrations made for this film.
"""
from engine import (HILITE, MUSTARD, RUST, WHITE, BigText, Counter, Film, GeoMap, PenMark, Print,
                    RegionFill, Stamp, StringLine, XMarker)

INK = (30, 26, 22)
CREAM = (244, 240, 232)
K = 48000


def build_film(doc):
    L, E = doc.L, doc.E
    film = Film(doc.duration, fps=30, look="green")
    cam, foc, cue = film.cam, film.focus, film.cue

    aeg = film.add(GeoMap(doc.map("aegean"), K, look="explainer"))
    pin = aeg.place("Antikythera")                                   # (-1132, 930)

    # ------------------------------------------------------------------ 1  COLD OPEN + MAP (0-6 s)
    film.add(BigText("2,000 YEARS OLD", -340, -5500, 880, 0.15, t_out=L(3) + 0.6, type_on=0.7, bar=HILITE, bar_h=0.92,
                     rgb=INK, shadow=False))
    film.add(RegionFill(aeg, ["Greece"], RUST, L(2) + 0.2, to_rgb=MUSTARD, t_change=L(5) + 0.4))
    film.add(XMarker(*pin, "ANTIKYTHERA", t_in=L(2) + 0.9, side="right", size=3.0, label_size=170))

    # ------------------------------------------------------------------ 2  THE WRECK (6-13 s)
    wreck = film.add(Print("WRECK", 1250, 5900, 3200, rot=1.8, t_in=L(3) - 0.05, label="ILLUSTRATION: THE WRECK", label_t=L(3) + 0.3))
    film.add(StringLine(pin, (1250 - 1250, 5900 - 1000), t_in=L(3) + 0.1, dur=0.8, sag=0.03, width=18, persist=True))
    film.add(BigText("1900–1901", -1100, 4300, 640, L(4) - 0.05, type_on=0.5, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))
    film.add(PenMark("ellipse", *pin, 1300, 800, t_in=L(4) + 1.2, dur=0.7, width=26, seed=3, rot=-2, rgb=CREAM))
    film.add(BigText("SPONGE DIVERS", -1000, 8300, 420, L(4) + 1.6, type_on=0.5, rgb=CREAM, hit=None))

    # ------------------------------------------------------------------ 3  THE FRAGMENT (13-21 s)
    frag = film.add(Print("FRAG", -950, 11700, 3000, rot=-1.6, t_in=L(5) - 0.05, label="ILLUSTRATION: BRONZE FRAGMENT", label_t=L(5) + 0.3))
    film.add(StringLine((1250 - 1250, 5900 + 1500), (-950, 11700 - 1700), t_in=L(5) - 0.2, dur=0.9, sag=0.04, width=18, persist=True))
    film.add(Counter(2050, 10000, 1250, 82, L(6) + 0.1, dur=0.9, caption="FRAGMENTS SURVIVE"))
    film.add(Counter(2050, 13100, 1250, 30, L(7) + 0.1, dur=0.9, caption="GEARS"))
    film.add(PenMark("ellipse", -950, 11700, 3300, 3200, t_in=L(8) + 0.1, dur=0.9, width=28, seed=5, rot=-2, rgb=CREAM))
    film.add(BigText("TEETH ≈ 1 MM", -500, 14600, 620, L(8) + 0.5, type_on=0.5, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))

    # ------------------------------------------------------------------ 4  THE RECONSTRUCTION (21-32 s)
    rec = film.add(Print("GEARS", 0, 19600, 3400, rot=1.1, t_in=L(9) - 0.05, label="RECONSTRUCTION (ILLUSTRATION)", label_t=L(9) + 0.3))
    film.add(StringLine((-950, 11700 + 1700), (0, 19600 - 1500), t_in=L(9) - 0.25, dur=0.9, sag=0.04, width=18, persist=True))
    film.add(BigText("SUN", -900, 21900, 760, L(9) + 1.7, type_on=0.4, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))
    film.add(BigText("MOON", 700, 23200, 760, L(10) + 0.2, type_on=0.4, rgb=CREAM, hit=None))
    film.add(BigText("ECLIPSES", -300, 24500, 700, L(10) + 1.4, type_on=0.5, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))
    film.add(Counter(1900, 17200, 1250, 223, L(11) + 0.1, dur=1.0, caption="MONTHS: THE ECLIPSE CYCLE"))
    film.add(Stamp("ECLIPSES PREDICTED", 100, 19600, size=330, rot=-7, t_in=L(11) + 1.6))

    # ------------------------------------------------------------------ 5  THE WHOLE MACHINE (32-45 s)
    mach = film.add(Print("MACH", 0, 29400, 3400, rot=-1.0, t_in=L(12) - 0.05, label="ILLUSTRATION: THE MECHANISM", label_t=L(12) + 0.3))
    film.add(StringLine((0, 19600 + 1500), (0, 29400 - 1800), t_in=L(12) - 0.25, dur=0.9, sag=0.04, width=18, persist=True))
    film.add(BigText("THE ANTIKYTHERA", 0, 32500, 600, L(13) + 0.3, type_on=0.6, rgb=CREAM, hit=None))
    film.add(BigText("MECHANISM", 0, 33450, 600, L(13) + 0.9, type_on=0.6, rgb=CREAM, hit=None))
    film.add(PenMark("underline", 0, 34500, 3400, 60, t_in=L(14) + 0.4, dur=0.6, width=30, seed=2, rgb=HILITE))
    film.add(BigText("OLDEST KNOWN", 0, 35700, 400, L(15) + 0.2, type_on=0.8, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))

    film.add(BigText("ASTRONOMICAL CALCULATOR", 0, 36800, 400, L(15) + 0.9, type_on=0.8, bar=HILITE, bar_h=0.92, rgb=INK, shadow=False))

    # ------------------------------------------------------------------ camera + spotlight
    cam(0.0, -340, -5500, 0.72, -0.8)
    cam(L(2) + 0.2, -335, -300, 0.40, 0.0)                    # pull back: the whole Aegean
    cam(L(2) + 2.6, pin[0], pin[1], 0.62, 0.4)                # land on the pin
    cam(L(3) + 0.6, 200, 3900, 0.46, -0.3)                    # follow the string down to the wreck
    cam(L(4) + 0.3, 200, 5900, 0.62, 0.8)
    cam(E(4) - 0.2, 300, 6500, 0.58, 0.4)
    cam(L(5) + 0.5, -300, 10700, 0.56, -0.5)                  # whip to the fragment cluster
    cam(L(6) + 0.8, 400, 11500, 0.50, 0.0)
    cam(L(8) + 0.3, -700, 12100, 0.72, 0.6)
    cam(E(8) + 0.1, -700, 12900, 0.62, 0.3)
    cam(L(9) + 0.5, 0, 19000, 0.55, 0.5)                      # whip to the reconstruction
    cam(L(10) + 0.3, 0, 22200, 0.62, -0.3)
    cam(L(11) + 0.4, 500, 20600, 0.5, 0.2)
    cam(E(11) + 0.2, 0, 22300, 0.5, 0.0)
    cam(L(12) + 0.5, 0, 28600, 0.5, -0.4)                     # whip to the machine
    cam(L(13) + 0.8, 0, 32900, 0.62, 0.0)
    cam(L(15) + 0.5, 0, 33900, 0.56, 0.0)
    cam(E(15) + 0.4, 0, 22500, 0.22, 0.0)                      # the final pull-back: one designed board
    cam(film.duration, 0, 17500, 0.185, 0.0)
    foc(0.0, -340, -5500, 2300, 0.45)
    foc(L(2) + 0.3, -335, -300, 9000, 0.25)
    foc(L(2) + 2.6, pin[0], pin[1], 2300, 0.5)
    foc(L(4) + 0.3, 1100, 5700, 2700, 0.55)
    foc(L(5) + 0.5, -300, 11500, 4800, 0.4)
    foc(L(8) + 0.3, -700, 12000, 2500, 0.55)
    foc(L(9) + 0.5, 0, 20500, 5200, 0.4)
    foc(L(12) + 0.5, 0, 29800, 4300, 0.45)
    foc(L(13) + 0.8, 0, 31000, 4800, 0.4)
    foc(E(15) + 0.4, 0, 20000, 36000, 0.12)
    return film
