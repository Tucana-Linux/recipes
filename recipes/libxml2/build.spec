---
name: libxml2
version: 2.15.2
src: https://download.gnome.org/sources/libxml2/2.15/libxml2-{version}.tar.xz
depends: [icu]
make_depends: [icu]
---
# Get Package

# Build
./configure --prefix=/usr           \
            --sysconfdir=/etc       \
	    --with-icu \
            --disable-static        \
            --with-history          \
	    --with-legacy \
	    --with-threads \
            PYTHON=/usr/bin/python3 \
            --docdir=/usr/share/doc/libxml2

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
