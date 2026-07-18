---
name: unbound
version: 1.24.2
src: https://nlnetlabs.nl/downloads/unbound/unbound-{version}.tar.gz
depends: [libevent, nettle]
extra_src:
  - https://www.linuxfromscratch.org/blfs/downloads/systemd/blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr     \
            --sysconfdir=/etc \
            --disable-static  \
            --with-pidfile=/run/unbound.pid &&

make 

# Install
sudo make DESTDIR=$PKG_DIR install
# Install systemd unit
tar -xvf blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
cd blfs-systemd-units-$BLFS_SYSTEMD_VER
make DESTDIR=$PKG_DIR install-unbound
# Done

sudo 
cp -rpv $PKG_DIR/* /
