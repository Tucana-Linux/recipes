---
name: wireless-tools
version: 29
src: https://hewlettpackard.github.io/wireless-tools/wireless_tools.{version}.tar.gz
patches:
  - wireless_tools-$PKG_VER-fix_iwlist_scanning-1.patch
---
#ARCH_PKG=wireless-tools
#ARCH_VAR=pkgver

# Get Package

# Build

make 

# Install
sudo make PREFIX=$PKG_DIR/usr/ INSTALL_MAN=/usr/share/man install
sudo make PREFIX=/usr INSTALL_MAN=/usr/share/man install
