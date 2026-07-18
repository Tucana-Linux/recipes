---
name: lame
version: 3.100
src: https://downloads.sourceforge.net/lame/lame-{version}.tar.gz
depends: [nasm, libsndfile]
---
# Get Package

# Build

./configure --prefix=/usr --enable-mp3rtp --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR pkghtmldir=/usr/share/doc/lame-$PKG_VER install
sudo make pkghtmldir=/usr/share/doc/lame-$PKG_VER install
