import argparse

def parse_cli_args():
    parser = argparse.ArgumentParser(description='Generate PDFs with specified options.')
    parser.add_argument('-o', '--output-dir', type=str, default='.',
                        help='Output directory for the generated PDFs (default: current directory)')
    parser.add_argument('-f', '--page-format', type=str, choices=['A4', 'Letter', 'Legal', 'A3'], default='A4',
                        help='Page format to use, e.g., A4, Letter, etc. (default: A4)')
    parser.add_argument('-m', '--margins', type=str, default='1in',
                        help='Page margins (e.g., "1in", "10mm") (default: 1in)')
    parser.add_argument('--no-wait-network-idle', action='store_true',
                        help='Do not wait for network idle before generating PDF')

    args = parser.parse_args()
    return args


def main():
    args = parse_cli_args()

    # Example usage - replace with actual PDF generation logic
    print(f"Output directory: {args.output_dir}")
    print(f"Page format: {args.page_format}")
    print(f"Margins: {args.margins}")
    wait_network_idle = not args.no_wait_network_idle
    print(f"Wait for network idle: {wait_network_idle}")
    
    # Here would follow the code to trigger the PDF generation using these arguments


if __name__ == '__main__':
    main()
