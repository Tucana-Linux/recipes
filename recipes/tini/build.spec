---
name: tini
version: 0.19.0
src: https://github.com/krallin/tini/archive/refs/tags/v{version}.tar.gz
depends: [glibc]
make_depends: [cmake]
---
# Get package

# Build
cmake -DCMAKE_BUILD_PREFIX=/usr          \
      -DCMAKE_BUILD_TYPE=Release         \
      -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
      .
make tini-static

# Install
sudo mkdir -p $PKG_DIR/usr/bin
