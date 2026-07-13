import logging
from scapy.all import wrpcap

def setup_logging():
   "
    Set up logging configuration.
    """
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def parse_filter(filter_expr):
    "   Parse and validate the BPF filter expression.

    :param filter_expr: BPF filter expression to parse.
    :return: Validated BPF filter expression.
    """
    if filter_expr:
        logging.info(f"Using filter: {filter_expr}")
        return filter_expr
    logging.info("No filter specified, capturing all packets.")
    return None

def save_packets(packets, output_file):
    """
    Save captured packets to a file in PCAP format.

    :param packets: List of captured packets.
    :param output_file: File to save packets to.
    "try:
        wrpcap(output_file, packets)
    except Exception as e:
        logging.error(f"Failed to save packets: {e}")