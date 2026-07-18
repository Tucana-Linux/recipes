---
name: intltool
version: 0.51.0
src: https://launchpad.net/intltool/trunk/{version}/+download/intltool-{version}.tar.gz
depends: [gettext, perl-xml-parser, autoconf, automake, bash, glibc, grep, perl, sed]
make_depends: [gettext, bash, gawk, glibc, make, perl, sed]
---
#ARCH_PKG=intltool
#ARCH_VAR=pkgver

# Get Package

# Build

sed -i 's:\\\${:\\\$\\{:' intltool-update.in
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
