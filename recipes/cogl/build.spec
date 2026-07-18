---
name: cogl
version: 1.22.8
src: https://download.gnome.org/sources/cogl/1.22/cogl-{version}.tar.xz
depends: [cairo, glu, gdk-pixbuf, mesa, pango, wayland, gst-plugins-base]
---
# Get Package

# Build

./configure --prefix=/usr  \
            --enable-gles1 \
            --enable-gles2 \
            --enable-{kms,wayland,xlib}-egl-platform \
            --enable-wayland-egl-server  

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
