---
name: caribou
version: 0.4.21
src: https://download.gnome.org/sources/caribou/0.4/caribou-{version}.tar.xz
depends: [at-spi2-core, gtk3, clutter, dconf, libxklavier]
patches:
  - unicode_to_keyval-symbol-check.patch
  - 3.patch
  - stop-patching-generated-gir.patch
---
# Get Package

# Build
export PYTHON=python3
autoreconf -fiv
 ./configure \
    --prefix=/usr \
    --sysconfdir=/etc \
    --localstatedir=/var \
    --enable-shared \
    --libexecdir=/usr/lib \
    --disable-gtk2-module \
    --disable-static \
    --disable-schemas-compile \

  sed -i -e 's/ -shared / -Wl,-O1,--as-needed\0/g' libtool

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

sudo
