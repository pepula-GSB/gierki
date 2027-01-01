export BLOCKSDS ?= /opt/wonderful/thirdparty/blocksds/core
NAME := ParadiseBeach
GAME_TITLE := Zoom Paradise
GAME_SUBTITLE := ParadiseBeach
GAME_AUTHOR := Island Run v22.1
GAME_ICON := $(BLOCKSDS)/sys/icon.bmp
NDSTOOL_ARGS := -uc 2
override ARCH := -marm -mcpu=arm946e-s+nofp
include $(BLOCKSDS)/sys/default_makefiles/rom_arm9/Makefile

# Build the SD package from the same linked program, with the original DS-only header.
.PHONY: twilight
twilight: $(ROM) $(ELF)
	$(BLOCKSDS)/tools/ndstool/ndstool -uc 0 -c build/ZoomParadise.nds \
		-7 $(ARM7ELF) -9 $(ELF) -b $(GAME_ICON) "$(GAME_FULL_TITLE)"
	python3 tools/twilight.py build/ZoomParadise.nds $(ROM) ZoomParadise_DSi.zip

# .incbin payloads are not covered by GCC's header dependency files.
$(BUILDDIR)/source/assets.s.o: $(wildcard assets/*.bin)
