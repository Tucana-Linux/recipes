---
name: gtkmm4
version: 4.22.0
src: https://download.gnome.org/sources/gtkmm/4.22/gtkmm-{version}.tar.xz
depends: [atkmm, gtk4, pangomm]
---
# Notes
# gtk4mm -
#  - pangomm
#    - libcairomm
#  - atkmm
#  - glibmm
#
# gtk3mm
#  - pangomm3 (really 2.46.x)
#    - libcairomm3 (really cairomm-1.14.x)
#  - atkmm3 (really 2.36.x)
#  - glibmm3 (really 2.66.x)
#
#  In Tucana 3.1 (June 2024) all the existing mm packages were renamed to 3 because of the
#  addition fo the gtk4mm packages

# Get Package

# Build

mkdir build1
cd build1

meson setup --prefix=/usr --buildtype=release .. 

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
