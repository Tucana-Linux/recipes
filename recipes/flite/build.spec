---
name: flite
version: 2.2
src: https://github.com/festvox/flite/archive/refs/tags/v{version}.tar.gz
depends: [alsa-lib]
make_depends: [wget]
---
# Get Package

# Build
  sed '/^#VOXES.*$/d; s/+//g; s/cmu_indic_lex/&\nVOXES = cmu_us_kal16 cmu_us_slt/' config/android.lv >config/archlinux.lv
    sed -i '/$(INSTALL) -m 755 $(BINDIR)\/flite_time $(DESTDIR)$(INSTALLBINDIR)/d' main/Makefile

./configure --prefix=/usr \
            --enable-shared \
            --with-audio=alsa 

make -j1
make get_voices

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
