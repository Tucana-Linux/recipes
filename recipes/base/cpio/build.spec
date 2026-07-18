---
name: cpio
version: 2.15
src: https://gnu.mirror.constant.com/cpio/cpio-{version}.tar.bz2
---
# Get Package

# Build

sed -i '/The name/,+2 d' src/global.c
./configure --prefix=/usr \
            --enable-mt   \
            --with-rmt=/usr/libexec/rmt &&
make &&
makeinfo --html            -o doc/html      doc/cpio.texi &&
makeinfo --html --no-split -o doc/cpio.html doc/cpio.texi &&
makeinfo --plaintext       -o doc/cpio.txt  doc/cpio.texi

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
