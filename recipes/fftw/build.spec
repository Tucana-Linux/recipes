---
name: fftw
version: 3.3.10
src: https://fftw.org/pub/fftw/fftw-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr    \
            --enable-shared  \
            --disable-static \
            --enable-threads \
            --enable-sse2    \
            --enable-avx     \
            --enable-avx2  

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
