import io, struct, pytest
from ids.pcap_reader import read_global_header

# Tests to write:
# 1. Little-endian microseconds: check endian, resolution, version, snaplen, and linktype
# 2. Big-endian microseconds
# 3. Nanoseconds
# 4. pcapng magic raises an error, with a message that mentions pcapng
# 5. Garbage bytes raise "Not a pcap file"
# 6. Too short input raises "File too short to be a pcap"

MAGIC_MICRO = 0xA1B2C3D4
MAGIC_NANO = 0xA1B23C4D

def make_header(endian="<", magic=MAGIC_MICRO, snaplen=65535, linktype=1):
    # Build 24-byte pcap global header
    return struct.pack(
        endian + "IHHIIII",
        magic,
        2, 4,   #version major, minor
        0,      #reserved1
        0,      #reserved2
        snaplen,
        linktype, # 1 = Ethernet
    )

def test_little_endian_microseconds():
    header = read_global_header(io.BytesIO(make_header()))

    assert header.endian == "<"
    assert header.resolution == "microseconds"
    assert header.major == 2
    assert header.minor == 4
    assert header.snaplen == 65535
    assert header.linktype == 1

def test_big_endian_microseconds():
    data = make_header(endian=">", snaplen=4096, linktype = 101)
    header = read_global_header(io.BytesIO(data))

    assert header.endian == ">"
    assert header.resolution == "microseconds"
    assert header.major == 2
    assert header.minor == 4
    assert header.snaplen == 4096
    assert header.linktype == 101

@pytest.mark.parametrize("endian", ["<", ">"])
def test_nanoseconds(endian):
    data = make_header(endian=endian, magic=MAGIC_NANO)
    header = read_global_header(io.BytesIO(data))

    assert header.endian == endian
    assert header.resolution == "nanoseconds"

def test_pcapng_raises():
    data = b"\x0a\x0d\x0d\x0a" + b"\x00" * 20

    with pytest.raises(ValueError, match=r"This is a pcapng file, not classic pcap"):
        read_global_header(io.BytesIO(data))

def test_garbage_raises():
    data = b"\xde\xad\xbe\xef" * 6

    with pytest.raises(ValueError, match=r"Not a pcap file"):
        read_global_header(io.BytesIO(data))

@pytest.mark.parametrize("length", [0,3,10,23])
def test_too_short_raises(length):
    data = make_header()[:length]

    with pytest.raises(ValueError, match=r"File too short to be a pcap"):
        read_global_header(io.BytesIO(data))