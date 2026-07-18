---
name: cryptsetup
version: 2.8.6
src: https://www.kernel.org/pub/linux/utils/cryptsetup/v2.8/cryptsetup-{version}.tar.xz
depends: [json-c, lvm, popt]
make_depends: [asciidoctor]
---
#ARCH_PKG=cryptsetup
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr \
            --disable-ssh-token

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
