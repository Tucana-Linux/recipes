---
name: parted
version: 3.6
src: https://gnu.mirror.constant.com/parted/parted-{version}.tar.xz
depends: [lvm]
make_depends: [texinfo]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static &&

make 
make -C doc html                                       &&
makeinfo --html      -o doc/html       doc/parted.texi &&
makeinfo --plaintext -o doc/parted.txt doc/parted.texi

# Install
sudo make DESTDIR=$PKG_DIR install

install -v -m755 -d /usr/share/doc/parted-$PKG_VER/html &&
install -v -m644    doc/html/* \
                    /usr/share/doc/parted-$PKG_VER/html &&
install -v -m644    doc/{FAT,API,parted.{txt,html}} \
                    /usr/share/doc/parted-$PKG_VER
sudo make install
