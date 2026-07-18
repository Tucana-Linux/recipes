---
name: libsndfile
version: 1.2.2
src: https://github.com/libsndfile/libsndfile/releases/download/{version}/libsndfile-{version}.tar.xz
depends: [flac, opus, libvorbis, sqlite, mpg123]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
            --docdir=/usr/share/doc/libsndfile-$PKG_VER 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
