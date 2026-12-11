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