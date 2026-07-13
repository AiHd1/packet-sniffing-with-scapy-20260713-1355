# Packet Sniffer with Scapy

## Description
This project is a packet sniffer built using the Scapy library. It allows you to capture and analyze network packets in real-time. The tool provides options to filter packets by protocol, save captured packets to a file, and display packet details.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/packet-sniffer.git
   cd packet-sniffer
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage Examples
1. Capture all packets:
   ```bash
   python main.py
   ```

2. Capture packets and save to a file:
   ```bash
   python main.py -o output.pcap
   ```

3. Capture only TCP packets:
   ```bash
   python main.py -f tcp
   ```

4. Capture packets on a specific interface:
   ```bash
   python main.py -i eth0
   ```

## Options
- `-i, --interface`: Specify the network interface to capture packets from (default: all interfaces).
- `-f, --filter`: Apply a BPF filter to capture specific types of packets (e.g., tcp, udp, icmp).
- `-o, --output`: Save captured packets to a file in PCAP format.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.