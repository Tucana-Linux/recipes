---
name: kbd
version: 2.9.0
src: https://www.kernel.org/pub/linux/utils/kbd/kbd-{version}.tar.xz
depends: [bash, coreutils, glibc]
---
# Get Package

# Build

sed -i '/RESIZECONS_PROGS=/s/yes/no/' configure
sed -i 's/resizecons.8 //' docs/man/man8/Makefile.in
./configure --prefix=/usr --disable-vlock

make 

# Install
sudo make DESTDIR=$PKG_DIR install
mkdir -pv           $PKG_DIR/usr/share/doc/kbd-$PKG_VER
cp -R -v docs/doc/* $PKG_DIR/usr/share/doc/kbd-$PKG_VER
