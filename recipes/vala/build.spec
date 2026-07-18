---
name: vala
version: 0.56.18
src: https://download.gnome.org/sources/vala/0.56/vala-{version}.tar.xz
depends: [glib]
make_depends: [graphviz]
patches:
  - 0001-valadoc-Fix-gvRenderData-to-match-graphviz-13.0.0.patch
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
