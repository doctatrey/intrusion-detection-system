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
- Map header fields to raw bytes
- Record traffic with tcpdump


## 2026-12-12

**Today's Goal:** Map header fields to raw bytes

**Did:**
- Created a new md file "mapping-bytes.md"
- Mapped packet headers to raw bytes successfully for future reference when parsing packets

**Learned:**
- Header fields
- Which fields share bytes
- How to read packet flags (0x10 in the flags means only ACK is set)
- TCP does not start at a fixed byte, it starts at 14 + (IHL * 4)

**What's next:** 
- Record traffic with tcpdump


## 2026-12-13

**Today's Goal:** Map pcap file header, record traffic with tcpdump

**Did:** 
- Recorded traffic locally, created a pcap file, and mapped global pcap headers to raw bytes.

**Learned:**
- Learned the pcap file structure: a 24-byte global header, then a 16-byte record header before every packet.
- I learned the fields of pcap headers and their purposes (Magic Number, Major/Minor Version, SnapLen, LinkType).
- I learned that Mac's byte order is little-endian.
- I learned the difference between little-endian and big-endian and how it actually applies in traffic. For example, a single pcap file mixes byte orders: pcap headers use the writing machine's order (little-endian on my Mac, detected from the magic number), while packet bytes are always big-endian

**Mistakes:**
- Flipped 00 00 08 00 incorrectly at first. You have to reverse the whole byte sequence, not the values within the bytes. 

**What's next:**
- Map 16-byte record header


## 2026-12-21

**Today's Goal:** Create (or start creating) global header parser.

**Did:**
- Wrote the first code of the project: a parser for the pcap global header.
- Added a command-line argument for the file path.
- Tested the success case and failure cases.

**Learned:**
- How struct format strings work: the byte-order character comes first, and each letter has a fixed size (H = 2 bytes, I = 4 bytes).
- The key idea for this: compare magic numbers as raw bytes before you know the byte order, then build the format string from what that tells you.
- sys.argv and exit codes (0 meaning success, anything else is an error)

**Mistakes:**
- Wrote open("file") instead of open(file), which passes a literal string rather than a variable
- Hard-coded a relative path, which breaks depending on where you run the script

**What's Next:**
- Map the 16-byte record header
- Turn the parser into a function that returns values
- Loop through the packets and print each one's timestamp and length

## 2026-12-28

**Todays Goals:** 
- Map 16-byte record header
- Turn parser into a function

**Did:**:
- Mapped the 16-byte record header using real bytes from an example capture, and verified it with the timestamp decodes to the exact minute I ran tcpdump, and 40+31351 lands on packet 2's record header.
- Refactored the global parser into read_global_header(f), which returns a frozen GlobalHeader dataclass
- Ran 5 manual tests including failure tests

**Learned:** 
- How to walk through a pcap file: read 16 bytes, take capture length, skip that many bytes, repeat.
- Captured length = original length means the packet was not truncated.
- Why read_global_header takes an open file instead of a path (the loop keeps reading where it stopped and tests can pass in fake bytes).

**Mistakes:**
- A missing file crashed with a traceback, because open() raises OSError, not ValueError. Fixed by catching both.

**What's next:**
- Automated tests with pytest and BytesIO
- The record-header loop

## 2026-12-29

**Todays goals:**
- Automated tests with pytest and BytesIO

**Did:**
- Set up pytest: tests/test_pcap_reader/py and an empty ids/__init__.py, and running python from repo root
- Wrote 10 tests covering both byte orders, both timestamp resolutions, pcapng, garbage input, and four lengths of truncated input
- Broke the parser on purpose (pcapng typo) and confirmed a test caught it

**Learned:**
- What a test is: arrange -> act -> assert, and why automated tests catch regressions that manual testing misses
- io.BytesIO makes bytes behave like a file, so tests don't need real captures
- struct.pack builds test input. Packing the magic number as an integer with the chosen byte order produces the correct byte sequence automatically
- @pytest.mark.parametrize runs one test with several inputs
- pytest.raises(..., match=...) checks the error message, and only needs to match part of it

**Mistakes:**
- Real dataclass fields like a dict (header["endian"]) instead of header.endian
- The tests expected error messages that didn't match the real ones. A failing test can mean the test itself is wrong.

**What's next:**
- The record header loop