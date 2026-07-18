---
name: exo
version: 4.21.0
src: https://archive.xfce.org/src/xfce/exo/4.21/exo-{version}.tar.bz2
depends: [gtk3, libxfce4ui, libxfce4util]
---
# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc &&
make 

# Install
make DESTDIR=$PKG_DIR install
make install
