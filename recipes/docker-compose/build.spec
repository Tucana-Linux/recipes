---
name: docker-compose
version: 5.1.1
src: https://github.com/docker/compose/archive/refs/tags/v{version}.tar.gz
depends: [docker, docker-buildx]
make_depends: [go]
---
# Credit to arch for build instructions for all docker related packages

# Get package

# Build
export GOPATH=/blfs/builds/$DIR
GO_LDFLAGS="-linkmode=external -compressdwarf=false -X=github.com/docker/compose/v5/internal.Version=$PKGVER"
go build -ldflags "$GO_LDFLAGS" -trimpath -tags "e2e,kube" -o compose ./cmd

# Install
install -Dm755 compose $PKG_DIR/usr/lib/docker/cli-plugins/docker-compose
install -d $PKG_DIR/usr/bin
ln -sfv /usr/lib/docker/cli-plugins/docker-compose $PKG_DIR/usr/bin/docker-compose
