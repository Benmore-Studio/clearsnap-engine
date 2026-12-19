#!/usr/bin/env python3
# The C sources are compiled with absolute paths, so every assert() in TeX Live, HarfBuzz, Graphite, fontconfig and
# expat stores the full path of its source file in busytex.wasm: about 150 strings that name the directory the build
# ran in. They are only ever printed when an assertion fails. This replaces the build directory in each of them with
# a neutral path of the same length, so no byte moves and nothing else in the binary changes.
#   python3 strip-build-path.py <busytex.wasm> <build directory>
# Prints how many strings it changed; exits 1 when the build directory is still in the file afterwards.
import sys

path, build_dir = sys.argv[1], sys.argv[2].rstrip('/').encode()
neutral = b'/build'
if len(build_dir) < len(neutral):
    sys.exit(f'build directory is shorter than {neutral.decode()}: nothing to pad')
# "/build" followed by slashes: still reads as a path, and the length is unchanged.
replacement = neutral + b'/' * (len(build_dir) - len(neutral))
data = open(path, 'rb').read()
count = data.count(build_dir)
patched = data.replace(build_dir, replacement)
assert len(patched) == len(data)
if count:
    open(path, 'wb').write(patched)
print(f'{count} build-directory strings replaced in {path}')
sys.exit(1 if build_dir in patched else 0)
