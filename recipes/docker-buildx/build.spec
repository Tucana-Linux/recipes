---
name: docker-buildx
version: 0.32.1
src: https://github.com/docker/buildx/archive/refs/tags/v{version}.tar.gz
depends: [glibc]
make_depends: [go, git]
---
REPO_PATH="github.com/docker/buildx"

# Get Package

# Build

go build -mod=vendor -o docker-buildx -ldflags "-linkmode=external \
  -compressdwarf=false \
  -X $REPO_PATH/version.Version=${PKG_VER} \
  -X $REPO_PATH/version.Package=$REPO_PATH" \
  ./cmd/buildx

# Install
install -Dm755 docker-buildx $PKG_DIR/usr/lib/docker/cli-plugins/docker-buildx
