---
name: network-manager
version: 1.56.0
src: https://gitlab.freedesktop.org/NetworkManager/NetworkManager/-/releases/{version}/downloads/NetworkManager-{version}.tar.xz
depends: [libpsl, jansson, libndp, dhcpcd, iptables, newt, nss, pygobject3, systemd, upower, wpa_supplicant, curl]
make_depends: [libnvme, modem-manager]
---
# Get Package

# Build

grep -rl '^#!.*python$' | xargs sed -i '1s/python/&3/'

mkdir build
cd build

meson setup --prefix=/usr              \
      --buildtype=release        \
      -Dlibaudit=no              \
      -Dnmtui=true               \
      -Dovs=false                \
      -Dppp=false                \
      -Dselinux=false            \
      -Dqt=false                 \
      -Dsession_tracking=systemd \
      -Dmodem_manager=false \
      ..
ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo 
cp ../NetworkManager.conf $PKG_DIR/etc/NetworkManager/NetworkManager.conf
