# pcap header
**Format:**
Left column: The offset of the first byte in the row, in hex. For example, 00000010 is byte 16 and 00000020 is byte 32. 

Middle column: The 16 bytes.

Right column: The bytes shown as plain text.

The global header is 24 bytes 

Pcap headers use the writing machine's byte order (little-endian on Mac). Packet bytes are always big-endian.

**Magic Number**
An unsigned magic number, whose value is either the hex number 0xA1B2C3D4 or 0xA1B23C4D.
If it is 0xA1B2C3D4: timestamps in Packet Records are in seconds and microseconds.
If it is 0xA1B23C4D: timestamps in Packet Records are in seconds and nanoseconds.
Offset: 0 
Length: 4 bytes
Example: d4 c3 b2 a1 (little-endian; timestamps are in seconds and microseconds)

**Major Version**
An unsigned integer, giving the number of the current major version of the format.
Offset: 4 bytes
Length: 2 bytes
Example: 02 00 (2 in decimal (little endian); Version so far is 2.x)

**Minor Version**
An unsigned integer, giving the number of the current minor version of the format.
Offset: 6 bytes
Length: 2 bytes
Example: 04 00 (4 in decimal (little endian): Version is 2.4)

**Reserved1**
not used, should be filled with 0 by pcap file writers and must be ignored by pcap readers.
Offset: 8 bytes
Length: 4 bytes
Example: 00 00 00 00 (Should be 0)

**Reserved2**
not used, should be filled with 0 by pcap file writers and must be ignored by pcap readers.
Offset: 12 bytes
Length: 4 bytes
Example: 00 00 00 00 (Should be 0)

**SnapLen**
An unsigned integer that indicates the maximum number of octets captured from each packet. If no limit was specified, the value should be a number greater than or equal to the largest packet length in the file. Packets longer than SnapLen are truncated in the file.
Offset: 16 bytes
Length: 4 bytes
Example: 00 00 08 00 (524288 in decimal (little-endian), correct length)

**LinkType and additional information**
An unsigned integer that contains the link-layer type of packets in the file and may contain additional information
Offset: 20 bytes
Length: 4 bytes
Example: 00 00 00 00 (0 in decimal, matches tcpdump's link-type NULL)

# pcap record header
The first record header starts at byte 24 of the file.

**Seconds Value**
Represents the number of seconds that have elapsed since 1970-01-01
Offset: 0 bytes
Length: 4 bytes
Example: fd 71 1f 6b (Decimal value is 1,797,222,909 => giving almost 57 years, or exactly 2026-12-14 04:35:09 UTC)

**Microsecond or Nanosecond Value**
Represents the number of microseconds or nanoseconds that have elapsed since that seconds. The Magic Number field indicates whether the values of the Timestamp units are in nanoseconds or microseconds.
Offset: 4 bytes
Length: 4 bytes
Example: d7 8f 02 00 (Decimal value is 167,895, giving 0.167895 seconds)

**Captured Packet Length**
An unsigned integer that indicates the number of octets captured from the packet.
Offset: 8 bytes
Length: 4 bytes
Example: 37 01 00 00 (Decimal value is 311, giving 311 bytes saved in the file for this packet)

**Original Packet Length**
An unsigned integer that indicates the number of octets of packet data that would have been provided had the packet not been truncated to the snapshot length for the interface or to a length limit imposed by the capture mechanism.
Offset: 12 bytes
Length: 4 bytes
Example: 37 01 00 00 (Decimal value is 311, giving 311 bytes on the wire)

## Loop Logic
Read 16 bytes -> Take captured length -> Skip that many bytes -> Repeat