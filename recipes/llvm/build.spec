---
name: llvm
version: 21.1.8
src: https://github.com/llvm/llvm-project/releases/download/llvmorg-{version}/llvm-{version}.src.tar.xz
depends: [glibc]
make_depends: [cmake]
subpackage:
  clang:
    depends: [glibc, gcc, llvm]
  compiler-rt:
    depends: [libgcc]
---
# Get Package

# Build LLVM Base
grep -rl '#!.*python' | xargs sed -i '1s/python$/python3/'
sed 's/utility/tool/' -i utils/FileCheck/CMakeLists.txt
mkdir build
cd build

CC=gcc CXX=g++                                  \
cmake -DCMAKE_INSTALL_PREFIX=/usr               \
      -DLLVM_ENABLE_FFI=ON                      \
      -DCMAKE_BUILD_TYPE=Release                \
      -DLLVM_BUILD_LLVM_DYLIB=ON                \
      -DLLVM_LINK_LLVM_DYLIB=ON                 \
      -DLLVM_ENABLE_RTTI=ON                     \
      -DLLVM_TARGETS_TO_BUILD="host;AMDGPU;BPF" \
      -DLLVM_BINUTILS_INCDIR=/usr/include       \
      -DLLVM_INCLUDE_BENCHMARKS=OFF             \
      -Wno-dev -G Ninja ..         

ninja

# Install LLVM Base
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

# Just 1 make depend line, just needs to picked up by autobuild
echo "cmake" > $PKG_DIR/make-depends

# Build Clang
cd clang
grep -rl '#!.*python' | xargs sed -i '1s/python$/python3/'

mkdir build
cd build

CC=gcc CXX=g++                                  \
cmake -DCMAKE_INSTALL_PREFIX=/usr               \
      -DLLVM_ENABLE_FFI=ON                      \
      -DLLVM_INCLUDE_TESTS=OFF                  \
      -DCMAKE_BUILD_TYPE=Release                \
      -DLLVM_BUILD_LLVM_DYLIB=ON                \
      -DLLVM_ENABLE_RTTI=ON                     \
      -DLLVM_TARGETS_TO_BUILD="host;AMDGPU;BPF" \
      -DCLANG_DEFAULT_PIE_ON_LINUX=ON           \
      -Wno-dev -G Ninja ..

ninja

# Install Clang
sudo  DESTDIR=$CLANG_DIR ninja install
sudo ninja install

# Build Compiler-RT
cd compiler-rt
grep -rl '#!.*python' | xargs sed -i '1s/python$/python3/'
mkdir build
cd build

CC=gcc CXX=g++                                  \
cmake -DCMAKE_INSTALL_PREFIX=/usr               \
      -DLLVM_ENABLE_FFI=ON                      \
      -DLLVM_INCLUDE_TESTS=OFF                  \
      -DCMAKE_BUILD_TYPE=Release                \
      -DLLVM_BUILD_LLVM_DYLIB=ON                \
      -DLLVM_LINK_LLVM_DYLIB=ON                 \
      -DLLVM_ENABLE_RTTI=ON                     \
      -DLLVM_TARGETS_TO_BUILD="host;AMDGPU;BPF" \
      -DLLVM_BINUTILS_INCDIR=/usr/include       \
      -DLLVM_INCLUDE_BENCHMARKS=OFF             \
      -DCLANG_DEFAULT_PIE_ON_LINUX=ON           \
      -Wno-dev -G Ninja ..         

ninja

# Install Compiler-RT
sudo  DESTDIR=$COMPILER_RT_DIR ninja install
sudo ninja install

# Cleanup cmake modules
