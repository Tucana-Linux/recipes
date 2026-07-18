---
name: alsa-lib
version: 1.2.15.3
src: https://www.alsa-project.org/files/pub/lib/alsa-lib-{version}.tar.bz2
depends: [alsa-ucm-conf, alsa-topology-conf]
---
# Get Package

# Build

./configure

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
