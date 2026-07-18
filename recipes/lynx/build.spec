---
name: lynx
version: 2.9.2
src: https://invisible-mirror.net/archives/lynx/tarballs/lynx{version}.tar.bz2
make_depends: [zip, unzip]
---
# Get Package

# Build

./configure --prefix=/usr           \
            --sysconfdir=/etc/lynx  \
            --with-zlib             \
            --with-bzlib            \
            --with-ssl              \
            --with-screen=ncursesw  \
            --enable-locale-charset \
            --datadir=/usr/share/doc/lynx

make 

# Install
sudo make DESTDIR=$PKG_DIR install-full
sudo make install-full
chgrp -v -R root $PKG_DIR/usr/share/doc/lynx/lynx_doc
