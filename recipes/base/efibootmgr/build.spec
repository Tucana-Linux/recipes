---
name: efibootmgr
version: 18
src: https://github.com/rhboot/efibootmgr/archive/{version}/efibootmgr-{version}.tar.gz
depends: [efivar, popt]
---
# Get Package

# Build

make EFIDIR=TUCANA EFI_LOADER=grubx64.efi 

# Install
make DESTDIR=$PKG_DIR install EFIDIR=TUCANA
