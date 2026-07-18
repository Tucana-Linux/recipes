---
name: gdm
version: 50.0
src: https://download.gnome.org/sources/gdm/$(echo {version} | cut -c-2)/gdm-{version}.tar.xz
depends: [accounts-service, gtk3, iso-codes, itstool, libcanberra, libdaemon, keyutils, inetutils]
---
# Get Package

# Build
mkdir build &&
cd    build &&

meson setup --prefix=/usr               \
      --buildtype=release         \
      -Dgdm-xsession=true \
      -Dinitial-vt=7 \
      -D run-dir=/run/gdm \
      -Ddefault-pam-config=lfs ..

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install

sudo 
sudo
