---
name: libsamplerate
version: 0.2.2
src: https://github.com/libsndfile/libsamplerate/releases/download/{version}/libsamplerate-{version}.tar.xz
depends: [alsa-lib, libsndfile]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
