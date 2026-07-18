---
name: libvpx
version: 1.16.0
src: https://github.com/webmproject/libvpx/archive/v{version}/libvpx-{version}.tar.gz
depends: [which, libgcc]
make_depends: [nasm, yasm, which]
---
# Get Package

# Build

sed -i 's/cp -p/cp/' build/make/Makefile

mkdir libvpx-build            &&
cd    libvpx-build            &&

../configure --prefix=/usr    \
             --enable-shared  \
             --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
