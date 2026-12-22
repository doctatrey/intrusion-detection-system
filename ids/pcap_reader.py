import struct
import sys

# Creating command-line arguments
if len(sys.argv) != 2:
    print("Usage: pcap_reader.py <pcap file>")
    sys.exit(1)

file = sys.argv[1]

# Fields needed
# Magic: Length = 4 bytes
# Version: 
    # Major: Length = 2 bytes
    # Minor: Length = 2 bytes
# Reserved Fields:
    # Reserved1: Length = 4 bytes
    # Reserved2: Length = 4 bytes
# SnapLen: Length = 4 bytes
# LinkType: Length = 4 bytes

GLOBAL_HEADER_LEN = 24

# Magic bytes. First 4 bytes -> (struct byte order, timestamp resolution)
MAGIC = {
    b"\xa1\xb2\x3c\x4d": (">", "nanoseconds"), # big-endian, nanoseconds
    b"\x4d\x3c\xb2\xa1": ("<", "nanoseconds"), # little-endian, nanoseconds
    b"\xa1\xb2\xc3\xd4": (">", "microseconds"), # big-endian, microseconds
    b"\xd4\xc3\xb2\xa1": ("<", "microseconds") # little-endian, microseconds
}

with open(file, "rb") as f:
    header = f.read(GLOBAL_HEADER_LEN)

if len(header) < GLOBAL_HEADER_LEN:
    raise ValueError("File too short to be a pcap")

magic = header[:4]
if magic == b"\x0a\x0d\x0d\x0a":
    raise ValueError("This is a pcapng file, not classic pcap")
if magic not in MAGIC:
    raise ValueError(f"Not a pcap file (magic: {magic.hex()})")

endian, resolution = MAGIC[magic]

# HHIIII covers the 20 bytes. H is an unsigned 2-byte int and I is an unsigned 4-byte int
major, minor, reserved1, reserved2, snaplen, linktype = struct.unpack(endian + "HHIIII", header[4:])

print(f"Magic: {magic.hex()} ({resolution})")
print(f"Version: {major}.{minor}")
print(f"Reserved1: {reserved1}")
print(f"Reserved2: {reserved2}")
print(f"SnapLen: {snaplen}")
print(f"LinkType: {linktype}")