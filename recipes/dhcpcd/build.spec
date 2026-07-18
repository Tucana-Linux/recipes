---
name: dhcpcd
version: 10.3.1
src: https://github.com/NetworkConfiguration/dhcpcd/releases/download/v{version}/dhcpcd-{version}.tar.xz
make_depends: [clang]
---
# Get Package

# Build

./configure --prefix=/usr                \
            --sysconfdir=/etc            \
            --libexecdir=/usr/lib/dhcpcd \
            --dbdir=/var/lib/dhcpcd      \
            --runstatedir=/run           \
            --disable-privsep            \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
install  -v -m700 -d $PKG_DIR/var/lib/dhcpcd
