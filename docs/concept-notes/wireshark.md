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
