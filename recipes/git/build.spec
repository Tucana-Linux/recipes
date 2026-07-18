---
name: git
version: 2.53.0
src: https://www.kernel.org/pub/software/scm/git/git-{version}.tar.xz
depends: [curl]
---
# Get Package

# Build

./configure --prefix=/usr \
            --with-gitconfig=/etc/gitconfig \
            --with-python=python3

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
