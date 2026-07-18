---
name: procps-ng
version: 4.0.6
src: https://sourceforge.net/projects/procps-ng/files/Production/procps-ng-{version}.tar.xz
make_depends: [bash, binutils, coreutils, gcc, glibc, make, ncurses]
---
#ARCH_PKG=procps-ng
#ARCH_VAR=pkgver

# Get Package

# Build
./configure --prefix=/usr                            \
            --disable-static                         \
            --disable-kill                           \
            --with-systemd

make src_w_LDADD='$(LDADD) -lsystemd' 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
