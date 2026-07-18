---
name: arch-install-scripts
version: 1
depends: [asciidoc, coreutils]
---
#URL=

# Get Package
bash pkg-tar/arch-install-scripts

# Build

make 

# Install
sudo make DESTDIR=$PKG_DIR PREFIX=/usr install
