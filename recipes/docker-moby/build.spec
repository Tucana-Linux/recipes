---
name: docker-moby
version: 29.3.0
src: https://github.com/moby/moby/archive/refs/tags/docker-v{version}.tar.gz
depends: [glibc]
make_depends: [go]
---
# Get package

# Build 
export DOCKER_BUILDTAGS="seccomp journald"
export VERSION=$PKG_VER
export DOCKER_GITCOMMIT="report-bugs-to-tucana-not-docker-upstream"
hack/make.sh dynbinary

# Install
sudo mkdir -p $PKG_DIR/usr/bin
cd contrib
install -Dm644 "init/systemd/docker.service" $PKG_DIR/usr/lib/systemd/system/docker.service
install -Dm644 "init/systemd/docker.socket" $PKG_DIR/usr/lib/systemd/system/docker.socket
