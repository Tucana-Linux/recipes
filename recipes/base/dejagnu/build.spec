---
name: dejagnu
version: 1.6.3
src: https://gnu.mirror.constant.com/dejagnu/dejagnu-{version}.tar.gz
depends: [expect, bash]
make_depends: [glibc, texinfo, coreutils, diffutils, expect, gcc, grep, make, sed, texinfo]
---
# Get Package

# Build

mkdir -v build
cd       build

../configure --prefix=/usr
makeinfo --html --no-split -o doc/dejagnu.html ../doc/dejagnu.texi
makeinfo --plaintext       -o doc/dejagnu.txt  ../doc/dejagnu.texi

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

install -v -dm755  /usr/share/doc/dejagnu-$PKG_VER
install -v -m644   doc/dejagnu.{html,txt} /usr/share/doc/dejagnu-$PKG_VER
install -v -dm755  /pkgs/dejagnu//usr/share/doc/dejagnu-$PKG_VER
install -v -m644   doc/dejagnu.{html,txt} /pkgs/dejagnu/usr/share/doc/dejagnu-$PKG_VER
