#!/usr/bin/env python3
import argparse
from scanner.core import scan_target

def main():
    parser = argparse.ArgumentParser(description='Simple vulnerability scanner')
    parser.add_argument('target', help='Target URL to scan')
    parser.add_argument('--output', '-o', help='Output report file (markdown)')
    parser.add_argument('--config', '-c', help='Path to config YAML', default='config/sample_config.yaml')
    args = parser.parse_args()

    findings = scan_target(args.target, config_path=args.config)
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(findings.get('markdown_report') or findings.get('summary'))
        print(f"Report written to {args.output}")
    else:
        print(findings.get('summary'))

if __name__ == '__main__':
    main()
