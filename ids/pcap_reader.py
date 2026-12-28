# Imports
import struct
import sys
from dataclasses import dataclass

## Constants
GLOBAL_HEADER_LEN = 24

# Magic bytes. First 4 bytes -> (struct byte order, timestamp resolution)
MAGIC = {
    b"\xa1\xb2\x3c\x4d": (">", "nanoseconds"), # big-endian, nanoseconds
    b"\x4d\x3c\xb2\xa1": ("<", "nanoseconds"), # little-endian, nanoseconds
    b"\xa1\xb2\xc3\xd4": (">", "microseconds"), # big-endian, microseconds
    b"\xd4\xc3\xb2\xa1": ("<", "microseconds") # little-endian, microseconds
}
PCAPNG_MAGIC = b"\x0a\x0d\x0d\x0a"

@dataclass(frozen=True)
class GlobalHeader:
    magic: bytes 
    endian: str # prefix: ">" or "<"
    resolution: str # "microseconds" or "nanoseconds"
    major: int 
    minor: int 
    reserved1: int 
    reserved2: int 
    snaplen: int 
    linktype: int

def read_global_header(f) -> GlobalHeader:
    header = f.read(GLOBAL_HEADER_LEN)

    magic = header[:4]
    if magic == PCAPNG_MAGIC:
        raise ValueError("This is a pcapng file, not classic pcap")
    if len(magic) == 4 and magic not in MAGIC:
        raise ValueError(f"Not a pcap file (magic: {magic.hex()})")
    if len(header) < GLOBAL_HEADER_LEN:
        raise ValueError("File too short to be a pcap")

    endian, resolution = MAGIC[magic]

    # HHIIII covers the 20 bytes. H is an unsigned 2-byte int and I is an unsigned 4-byte int
    major, minor, reserved1, reserved2, snaplen, linktype = struct.unpack(endian + "HHIIII", header[4:])

    return GlobalHeader(
        magic=magic,
        endian=endian,
        resolution=resolution,
        major=major,
        minor=minor,
        reserved1=reserved1,
        reserved2=reserved2,
        snaplen=snaplen,
        linktype=linktype,
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: pcap_reader.py <pcap file>", file=sys.stderr)
        sys.exit(1)
    
    try:
        with open(sys.argv[1], "rb") as f:
            header = read_global_header(f)
    except (ValueError, OSError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    print(f"Magic: {header.magic.hex()} ({header.resolution})")
    print(f"Version: {header.major}.{header.minor}")
    print(f"Reserved1: {header.reserved1}")
    print(f"Reserved2: {header.reserved2}")
    print(f"SnapLen: {header.snaplen}")
    print(f"LinkType: {header.linktype}")