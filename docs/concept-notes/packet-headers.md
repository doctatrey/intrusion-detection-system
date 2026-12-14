**Destination:** 
Offset: 0 bytes
Length: 6 bytes
Example: 00 00 5e 00 53 00 

**Source:**
Offset: 6 bytes
Length: 6 bytes
Example: 00 00 5e 00 53 00

**Protocol Type (IPv4):**
Offset: 12 bytes
Length: 2 bytes
Example: 08 00

**Version + Header Length:**
These share a byte. The first value specifies the version and the second specifies the header length. They are 4 bits each.
Offset: 14 bytes
Length: 1 byte
Example: 45 (Version 4, 5x4 = 20 bytes)

**Explicit Congestion Notification + Differentiated Services Code Point:**
The first 6 bits specify DSCP, and the last two bits specify ECN. 00 (Not-EC): sender or receiver does not support ECN. 01/10 (ECT): Sender supports ECN and may mark bits if congestion is experienced. 11 (CE): Congestion Experienced
Offset: 15 bytes
Length: 1 byte
Example: 00

**Total Length:**
Offset: 16 bytes
Length: 2 bytes
Example: 05 8e (05 8e = 1422)

**Identification:**
Offset: 18 bytes
Length: 2 bytes
Example: 88 65 (0x8865 = 34917)

**Flags + Fragment Offset:**
The first 3 bits signify flags, while the last 13 bits signify the fragment offset.
Offset: 20 bytes
Length: 2 bytes
Example: 40 00

**Time to Live (TTL):**
Offset: 22 bytes
Length: 1 byte
Example: 30 (0x30 = 48)

**Protocol:**
Offset: 23 bytes
Length: 1 bytes
Example: 06 (TCP = 6)

**Header Checksum:**
Offset: 24 bytes
Length: 2 bytes
Example: 91 33 (0x9133)

**Source Address:**
Offset: 26 bytes
Length: 4 bytes
Example: c0 00 02 01 (c0 = 192, 00 = 0, 02 = 2, 01 = 1 => 192.0.2.1)

**Destination IP:**
Offset: 30 bytes
Length: 4 bytes
Example: c0 00 02 01 (c0 = 192, 00 = 0, 02 = 2, 01 = 1 => 192.0.2.1)

**Source Port:**
Offset: 14 + (IHL * 4)
Length: 2 bytes
Example: 01 bb

**Destination Port:**
Offset: 36 bytes
Length: 2 bytes
Example: dd 55

**Sequence Number:**
Offset: 38
Length: 4 bytes
Example: b2 5b 53 b8

**Acknowledgement Number:**
Offset: 42 bytes
Length: 4 bytes
Example: af 00 b6 b6

**TCP Data Offset + Accurate ECN:**
Top 4 bits are the TCP Data Offset
Offset: 46 bytes
Length: 1 byte
Example: 80 (0x8 * 4 = 32 bytes)

**Flags Byte:**
Each bit is one flag (CWR, ECE, URG, ACK, PSH, RST, SYN, FIN, from high to low).
Offset: 47 bytes
Length: 1 byte
Example: 10 (binary 00010000 => Only ACK flag is set)

**Window:**
Offset: 48 bytes
Length: 2 bytes
Example: 00 17

**Checksum:**
Offset: 50 bytes
Length: 2 bytes
Example: 37 e5

**Urgent Pointer:**
Offset: 52 bytes
Length: 2 bytes
Example: 00 00

**No-Operation Padding:**
Offset: 54 bytes
Length: 1 byte
Example: 01

**No-Operation Padding:**
Offset: 55 bytes
Length: 1 byte
Example: 01

**TCP Option Timestamps Kind:**
Offset: 56 bytes
Length: 1 byte
Example: 08

**TCP Option Timestamps Length:**
Offset: 57 bytes
Length: 1 byte
Example: 0a

**TCP Option Timestamp Value:**
Offset: 58 bytes
Length: 4 bytes
Example: 58 1f 57 2d

**TCP Option Timestamp Echo Reply:**
Offset: 62 bytes
Length: 4 bytes
Example: 32 b8 2e ea

**Data**
All other bytes