---
name: dmidecode
version: 3.7
src: https://download.savannah.gnu.org/releases/dmidecode/dmidecode-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build

make prefix=/usr CFLAGS="${CFLAGS}"

# Install
sudo make prefix=/usr DESTDIR=$PKG_DIR install
sudo make install
