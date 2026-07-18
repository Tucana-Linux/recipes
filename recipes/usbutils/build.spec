---
name: usbutils
version: 019
src: https://github.com/gregkh/usbutils/archive/v{version}/usbutils-{version}.tar.gz
depends: [libusb]
extra_src:
  - http://www.linux-usb.org/usb.ids
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
install -dm755 $PKG_DIR/usr/share/hwdata/
