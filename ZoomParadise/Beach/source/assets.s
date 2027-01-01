.section .rodata
.balign 4
.global song, songEnd, sky, palette, font
song: .incbin "assets/music.bin"
songEnd:
.global menuSong, menuSongEnd
menuSong: .incbin "assets/menu.bin"
menuSongEnd:
sky: .incbin "assets/sky.bin"
palette: .incbin "assets/palette.bin"
font: .incbin "assets/font.bin"
.balign 4
.global coast
coast: .incbin "assets/coast.bin"
.balign 4
.global raceui
raceui: .incbin "assets/raceui.bin"
.balign 4
.global festival
festival: .incbin "assets/festival.bin"
.balign 4
.global crewData, crewUV
crewData: .incbin "assets/crew.bin"
.balign 4
crewUV: .incbin "assets/crew_uv.bin"
.balign 4
.global corsairSong, corsairSongEnd
corsairSong: .incbin "assets/corsair.bin"
corsairSongEnd:
