---
name: findutils
version: 4.10.0
src: https://gnu.mirror.constant.com/findutils/findutils-{version}.tar.xz
depends: [bash, glibc]
make_depends: [bash, binutils, coreutils, gcc, gettext, glibc, grep, make, sed, texinfo]
---
# Get Package

# Build

case $(uname -m) in
    i?86)   TIME_T_32_BIT_OK=yes ./configure --prefix=/usr --localstatedir=/var/lib/locate ;;
    x86_64) ./configure --prefix=/usr --localstatedir=/var/lib/locate ;;
esac

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
