---
name: gnu-efi
version: 3.0.18
src: https://download.sourceforge.net/gnu-efi/gnu-efi-{version}.tar.bz2
---
# Get Package

# Build

  make 
  make -C lib 
  make -C gnuefi 
  make -C inc 

make 

# Install
sudo make INSTALLROOT=$PKG_DIR PREFIX=/usr install
sudo make PREFIX=/usr install
