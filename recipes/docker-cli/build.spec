---
name: docker-cli
version: 29.4.0
src: https://github.com/docker/cli/archive/refs/tags/v{version}.tar.gz
depends: [glibc, lvm, sqlite, runc, libtool, containerd, btrfs-progs, pigz, docker-buildx]
make_depends: [go]
---
# Credit to arch for build instructions for all docker related packages

# Get package

# Build
export GOPATH=/blfs/builds/$DIR
mkdir -p  $GOPATH/src/github.com/docker/
ln -sf $GOPATH $GOPATH/src/github.com/docker/cli

make  VERSION=$PKG_VER dynbinary
make manpages

# Install
sudo mkdir -p $PKG_DIR/usr/bin

sudo mkdir -p $PKG_DIR/usr/share/bash-completion/completions
sudo mkdir -p $PKG_DIR/usr/share/zsh/site-functions
sudo mkdir -p $PKG_DIR/usr/share/fish/vendor_completions.d
sudo ./build/docker completion bash > $PKG_DIR/usr/share/bash-completion/completions/docker
sudo ./build/docker completion zsh > $PKG_DIR/usr/share/zsh/site-functions/_docker
sudo ./build/docker completion fish > $PKG_DIR/usr/share/fish/vendor_completions.d/docker.fish

sudo mkdir -p $PKG_DIR/usr/share/man

sudo
