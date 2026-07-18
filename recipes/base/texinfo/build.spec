---
name: texinfo
version: 7.3
src: https://gnu.mirror.constant.com/texinfo/texinfo-{version}.tar.xz
depends: [glibc]
make_depends: [bash, binutils, coreutils, gcc, gettext, glibc, grep, make, ncurses, patch, sed]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

pushd /usr/share/info
  rm -v dir
  for f in *
    do install-info $f dir 2>/dev/null
  done
popd

pushd /pkgs/texinfo/usr/share/info
  rm -v dir
  for f in *
    do install-info $f dir 2>/dev/null
  done
popd
