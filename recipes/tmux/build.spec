---
name: tmux
version: 3.6a
src: https://github.com/tmux/tmux/releases/download/{version}/tmux-{version}.tar.gz
depends: [libevent, libutempter, systemd, ncurses]
---
# Get Package

# Build

./configure --prefix=/usr \
            --sysconfdir=/etc \
            --localstatedir=/var \
            --enable-systemd \
            --enable-utempter

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
