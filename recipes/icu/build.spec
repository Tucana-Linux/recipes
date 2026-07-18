---
name: icu
version: 77.1
src: https://github.com/unicode-org/icu/releases/download/release-{major}-1/icu4c-77_1-src.tgz
depends: [libgcc]
make_depends: [python, clang]
---
REFORMAT=$(echo $PKG_VER | sed 's/\./_/g')

# Get Package

# Build

cd source
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
