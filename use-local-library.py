"""Makes minimuxer use the device library built here instead of the one it downloads."""
import re
import sys

path = sys.argv[1]
source = open(path, encoding="utf-8").read()
source, count = re.subn(
    r'(?m)^(\s*)name: "IDevice",\s*url: "[^"]*",\s*checksum: "[^"]*"',
    r'\1name: "IDevice",\n\1path: "IDevice.xcframework"',
    source,
)
if count != 1:
    sys.exit(f"error: expected one IDevice download in {path}, found {count}")
open(path, "w", encoding="utf-8").write(source)
