# Learning Log

## 2026-12-10

**Today's Goal:** Understand what Wireshark does and capture my own traffic

**Did:**
- Installed Wireshark, captured ~5 minutes of browsing 
- Found multiple DNS query/response pairs
- Found multiple three-way handshakes (SYN -> SYN/ACK -> ACK)

**Learned:**
- Wireshark gets copies of packets from the OS
- Dissectors chain layer by layer to process packets. Starting with the Ethernet, then to IP, then to TCP/UDP.

**What's next:**
- Map header fields to raw bytes
- Figure out what the Type and Protocol fields do 
- Record traffic with tcpdump


## 2026-12-11

**Today's Goal:** Figure out what the Ethernet Type and IPv4 fields do

**Did:**
- I noticed all frames with broadcast destinations used ARP (0x0806)
    - This information will likely be useful when parsing frames.
    - The use for ARP with broadcast destinations is likely due to ARPs ability to map IP addresses to MAC addresses locally.

**Learned:**
- Ethernet types
- Fields in IPv4 packets and their meanings

**What's next:**
- Map header fields to raw bites
- Record traffic with tcpdump


## 2026-12-12

**Today's Goal:** Map header fields to raw bites

**Did:**
- Created a new md file "mapping-bites.md"
- Mapped packet headers to raw bytes successfully for future reference when parsing packets

**Learned:**
- Header fields
- Which fields share bytes
- How to read packet flags (0x10 in the flags means only ACK is set)
- TCP does not start at a fixed byte, it starts at 14 + (IHL * 4)

**What's next:** 
- Record traffic with tcpdump