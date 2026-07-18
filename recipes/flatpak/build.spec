---
name: flatpak
version: 1.16.6
src: https://github.com/flatpak/flatpak/releases/download/{version}/flatpak-{version}.tar.xz
depends: [gnupg, glib, libsoup, libxml2, dconf, systemd, libarchive, gpgme, fuse2, ostree, json-glib, appstream-glib, ostree, libseccomp, libxslt, docbook-xml, docbook-xsl, gtk-doc, dconf, p11-kit, avahi, xdg-desktop-portal, malcontent]
make_depends: [pyparsing, socat, docbook-xml5]
---
# Get Package

# Build

mkdir -p build
cd build
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
