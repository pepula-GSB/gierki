# Ogrodzenia między działkami według czerwonych linii użytkownika na zdjęciu satelitarnym (świat: wschód, północ w metrach).
import numpy as np, dom62 as d
from kup_domy import siatka
LINIE=[[(-22.7,79.1),(-25.9,85.9),(-0.9,95.2),(22.75,104.95)],      # północna granica działek 80 i 59
 [(-0.9,95.2),(8.9,66.6),(9.75,65.43)],                              # między 80/112 a 59
 [(39.4,92.6),(55.0,78.1),(50.6,68.4)],                              # 59 od strony żwirowej drogi i skrzyżowania
 [(50.3,55.2),(44.1,46.2)],[(40.6,40.6),(34.6,32.2),(26.4,21.4),(36.6,-3.5),(69.3,10.5),(50.3,55.2)],
 # drugi rysunek użytkownika: Kupiecka, Grawerska i środek
 [(86.9,34.9),(92.1,18.5),(95.35,9.7)],[(90.2,-18.05),(74.0,-24.2)],[(70.2,-25.6),(49.0,-33.6)],   # działka po 104 i działka 58; przerwa na końcu dojazdu
 [(69.3,10.5),(92.1,18.5)],
 [(36.6,-3.5),(40.9,-16.6),(49.0,-33.6),(67.3,-85.0),(70.5,-92.2),(97.0,-84.9)],               # długa linia środkiem, do stodoły 66
 [(14.5,-25.1),(40.9,-16.6)],                                                                  # między Lucyną a 94
 [(22.6,17.4),(26.4,21.4)],                                                                    # brama Lucyny do narożnika 61
 [(-8.0,-31.9),(-6.7,-41.5),(-4.1,-48.9),(12.4,-93.3)],[(11.9,-37.5),(-.3,-39.5)],             # za 77, 90, 88 i 101
 [(28.9,-58.8),(31.7,-62.8)],[(49.2,-92.8),(67.3,-85.0)],                                      # sad przy Grawerskiej
 [(132.2,-70.0),(145.4,-65.2)],[(145.4,-65.2),(140.9,-56.8),(136.1,-48.8),(126.4,-35.9),(123.3,-33.2),(119.0,-30.6)]]   # stodoła 66   # działka 61, przerwa na wjazd
def build(zr):
    d.G={};G=lambda p,h=0:[float(p[0]),float(p[1]),zr(float(p[0]),float(p[1]))+h]
    for L in LINIE: siatka(G,L,h=1.35)
    return d.G
