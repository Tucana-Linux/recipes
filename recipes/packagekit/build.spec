---
name: packagekit
version: 1.3.3
src: https://www.freedesktop.org/software/PackageKit/releases/PackageKit-{version}.tar.xz
depends: [sqlite, polkit, glib]
make_depends: [bash-completion]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
