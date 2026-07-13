import argparse
import logging
from scapy.all import sniff
from utils import setup_logging, parse_filter, save_packets

def main(interface, filter_expr, output_file):
    """
    Main function to start packet sniffing.

    :param interface: Network interface to capture packets from.
    :param filter_expr: BPF filter expression to apply.
    :param output_file: File to save captured packets.
    "try:
        logging.info(f"Starting packet sniffer on interface: {interface} with filter: {filter_expr}")
        packets = sniff(iface=interface, filter=filter_expr, prn=lambda x: logging.info(x.summary()))
        if output_file:
            save_packets(packets, output_file)
            logging.info(f"Packets saved to {output_file}")
    except Exception as e:
        logging.error(f"An error occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Packet Sniffer with Scapy")
    parser.add_argument("-i", "--interface", type=str, default=None, help="Network interface to capture packets from")
    parser.add_argument("-f", "--filter", type=str, default=None, help="BPF filter expression to apply")
    parser.add_argument("-o", "--output", type=str, default=None, help="File to save captured packets")

    args = parser.parse_args()
    setup_logging()
    filter_expr = parse_filter(args.filter)
    main(args.interface, filter_expr, args.output)