---
name: gucharmap
version: 17.0.0
src: https://gitlab.gnome.org/GNOME/gucharmap/-/archive/{version}/gucharmap-{version}.tar.bz2
depends: [accounts-service, gtk3, iso-codes, itstool, libcanberra, libdaemon, keyutils, inetutils]
make_depends: [unzip]
extra_src:
  - https://www.unicode.org/Public/$MAJOR.0.0/ucd/UCD.zip
  - https://www.unicode.org/Public/$MAJOR.0.0/ucd/Unihan.zip
---
# Get Package

# Build

mkdir build &&
cd    build &&

mkdir ucd                     &&
pushd ucd                     &&
  unzip ../../../UCD.zip      &&
  cp -v ../../../Unihan.zip . &&
popd                          &&

meson setup --prefix=/usr       \
            --strip             \
            --buildtype=release \
            -D ucd_path=./ucd   \
            -D docs=false       \
            .. 
ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install

sudo
