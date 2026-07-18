---
name: evolution
version: 3.60.1
src: https://download.gnome.org/sources/evolution/3.60/evolution-{version}.tar.xz
depends: [adwaita, evolution-data-server, gnome-autoar, itstool, libgdata, shared-mime-info, webkitgtk, enchant, gnome-desktop, gspell, libcanberra, libgweather, libnotify, openldap, clutter-gtk, geocode-glib, highlight]
make_depends: [highlight, intltool]
---
# Get Package

# Build
mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DSYSCONF_INSTALL_DIR=/etc  \
      -DENABLE_INSTALLED_TESTS=ON \
      -DENABLE_PST_IMPORT=OFF     \
      -DENABLE_YTNEF=OFF          \
      -DENABLE_CONTACT_MAPS=OFF   \
      -DENABLE_MARKDOWN=OFF       \
      -DENABLE_WEATHER=ON         \
      -G Ninja .. 

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
