---
name: patchutils
version: 0.4.5
src: http://cyberelk.net/tim/data/patchutils/stable/patchutils-{version}.tar.xz
depends: [patch, pcre2]
make_depends: [python]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
