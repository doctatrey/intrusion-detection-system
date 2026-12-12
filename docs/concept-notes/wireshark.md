# Wireshark

## High-level concept
Wireshark will capture and record a copy of every packet that travels through your network card
and translates that copy from raw bits into readable fields. Wireshark only watches, it does not
block or change any incoming traffic.

## How it works in practice
1. Wireshark gets the packets through a library called libcap. The OS hands the copies over while
your traffic carries on as normal. 
2. Wireshark has one "dissector" for each protocol, and they work in a chain. The Ethernet dissector
reads its layer, then passes what's left to the IP dissector, which passes what's left to the TCP or
UDP, and so on.
3. Wireshark then displays this data into three panes: a packet list (one line per packet), details
(the decoded layers as a tree), and bytes (the raw hex). 

Wireshark writes a .pcap or .pcapng file when you save a capture.

## Ethernet Types
IPv4: 0x0800
ARP: 0x0806
IPv6: 0x86dd
802.1Q VLAN Tagging: 0x8100
IPX: 0x8137 
EAPOL: (802.1X authentication): 0x888e
LLPD (Link Layer Discovery Protocol): 0x88cc

## IPv4 Fields
-Version (ip.version): Always 4 for IPv4
-Length (ip.len): Full size of the IPv4 packet (header + payload)
-Header Length (ip.hdr_len): Header size in bytes
-Flags (ip.flags): Controls bits for fragmentation 
-TTL (ip.ttl): Hop limited decremented by each router so looping packets get dropped
    - Linux/MacOS (64), Windows (128), Etc. (225)
-Fragment Offset (ip.frag_offset): Position of a fragment relative to the start of the original
payload. Non-zero values indicate a fragment after the first
-Identification (ip.id): Groups fragments belonging to the same original datagram
-Protocol (ip.proto): Identifies the next layer protocol inside the payload
    - 1 (ICMP), 6 (TCP), 17 (UDP), 50 (ESP)
-Header Checksum (ip.checksum): Verifies header integrity
-Source and Destination Address (ip.src, ip.dst, ip.addr): 32-bit addresses of the sender and receiver

