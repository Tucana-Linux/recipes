---
name: zsh
version: 5.9
src: https://www.zsh.org/pub/zsh-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr            \
            --sysconfdir=/etc/zsh    \
            --enable-etcdir=/etc/zsh \
            --enable-cap             \
            --enable-gdbm    

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
