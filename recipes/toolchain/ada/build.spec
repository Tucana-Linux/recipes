---
name: gcc
version: 14.2.0
src: https://gnu.mirror.constant.com/gcc/gcc-{version}/gcc-{version}.tar.xz
---
# This is just for the build system, this SHOULD NOT be pushed to the repo or packaged

# Get Package

PATH_HOLD=$PATH &&
export PATH=/opt/gcc/usr/bin:$PATH

# Build

sed -e '/m64=/s/lib64/lib/' \
    -e '/m32=/s/m32=.*/m32=..\/lib32$(call if_multiarch,:i386-linux-gnu)/' \
    -i.orig gcc/config/i386/t-linux64

    
mkdir -v build
cd       build
LD=ld
../configure --prefix=/usr            \
             LD=ld                    \
             --enable-languages=ada \
             --disable-multilib \
             --disable-bootstrap      \
             --with-system-zlib \
             --enable-default-pie        \
             --enable-default-ssp        \

make 

# Install
sudo make DESTDIR=/pkgs/ada install
