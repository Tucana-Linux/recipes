---
name: alsa-topology-conf
version: 1.2.5.1
src: https://www.alsa-project.org/files/pub/lib/alsa-topology-conf-{version}.tar.bz2
---
# Get Package

# Build

# Install
# credit to arch linux build-scripts
for dir in topology/*; do
    install -vDm 644 "$dir"/*.conf -t "$PKG_DIR/usr/share/alsa/topology/$(basename $dir)"
done
