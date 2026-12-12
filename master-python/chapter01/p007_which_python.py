import platform
import sys

print(sys.version_info >= (3, 12))   # new enough?
print(sys.implementation.name)       # which Python?
print(platform.python_version())     # exact version
