---
name: bash-completion
version: 2.17.0
src: https://github.com/scop/bash-completion/releases/download/{version}/bash-completion-{version}.tar.xz
depends: [bash]
---
# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
