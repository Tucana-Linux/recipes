---
name: binutils
version: 2.45
src: https://gnu.mirror.constant.com/binutils/binutils-{version}.tar.xz
---
# Get Package

# Build

mkdir -v build
cd       build

../configure --prefix=/usr       \
             --sysconfdir=/etc   \
             --enable-ld=default \
             --enable-plugins    \
             --enable-shared     \
             --disable-werror    \
             --enable-64-bit-bfd \
             --with-system-zlib \
             --enable-multilib \
             --with-bugurl=https://tucanalinux.org

make tooldir=/usr 

# Install
sudo make tooldir=/usr install
rm -fv /usr/lib/lib{bfd,ctf,ctf-nobfd,opcodes}.a
sudo make tooldir=/usr DESTDIR=$PKG_DIR install
rm -fv /pkgs/binutils/usr/lib/lib{bfd,ctf,ctf-nobfd,opcodes}.a
