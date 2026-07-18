---
name: man-db
version: 2.13.1
src: https://download.savannah.gnu.org/releases/man-db/man-db-{version}.tar.xz
depends: [groff, gdbm, bash, less, zlib]
---
# Get Package

# Build

./configure --prefix=/usr                         \
            --docdir=/usr/share/doc/man-db \
            --sysconfdir=/etc                     \
            --disable-setuid                      \
            --enable-cache-owner=bin              \
            --with-browser=/usr/bin/lynx          \
            --with-vgrind=/usr/bin/vgrind         \
            --with-grap=/usr/bin/grap             \
            --with-systemdtmpfilesdir=            \
            --with-systemdsystemunitdir=

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
