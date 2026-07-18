---
name: expect
version: 5.45.4
src: https://prdownloads.sourceforge.net/expect/expect{version}.tar.gz
depends: [glibc, tcl]
---
#ARCH_PKG=expect
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr           \
            --with-tcl=/usr/lib     \
            --enable-shared         \
            --mandir=/usr/share/man \
            --with-tclinclude=/usr/include

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

ln -svf expect$PKG_VER/libexpect$PKG_VER.so /usr/lib
ln -svf expect$PKG_VER/libexpect$PKG_VER.so /pkgs/expect/usr/lib
