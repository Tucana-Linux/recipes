---
name: nv-codec-headers
version: 12.1.14.0
src: https://github.com/FFmpeg/nv-codec-headers/releases/download/n{version}/nv-codec-headers-{version}.tar.gz
make_depends: [git]
---
#HOLD_TUCANA

# Get Package

# Build

# Thanks arch for build instructions
make PREFIX=/usr 
sed -n '4,25p' include/ffnvcodec/nvEncodeAPI.h > LICENSE
sed -i '1,22s/^.\{,3\}//' LICENSE

# Install
sudo make PREFIX=/usr DESTDIR=$PKG_DIR install
install -Dm 644 LICENSE -t $PKG_DIR/usr/share/licenses/ffnvcodec-headers/
