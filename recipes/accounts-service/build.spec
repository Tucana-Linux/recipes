---
name: accounts-service
version: 23.13.9
src: https://www.freedesktop.org/software/accountsservice/accountsservice-{version}.tar.xz
depends: [polkit, systemd, glib, libxcrypt]
make_depends: [polkit, systemd, gobject-introspection, meson, ninja]
---
# Inital setup as this is the only package in the repo that cannot be built as r
useradd -m builder42737

# Get Package
cd /home/builder42737
chown -R builder42737:builder42737 .
# Build

mv tests/dbusmock{,-tests}

sed -e '/accounts_service\.py/s/dbusmock/dbusmock-tests/' \
   -i tests/test-libaccountsservice.py
sed -i '/^SIMULATED_SYSTEM_LOCALE/s/en_IE.UTF-8/en_HK.iso88591/' tests/test-daemon.py

mkdir build
cd build
chown -R builder42737:builder42737 .
su builder42737 -c "meson --prefix=/usr       \
      --buildtype=release \
      -Dadmin_group=wheel   \
      .."

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

cd /home/builder42737
userdel builder42737
