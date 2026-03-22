#!/usr/bin/env python3
"""Generate evaluation report."""

import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--experiment", required=True)
    args = parser.parse_args()
    
    print(f"Generating report for {args.experiment}...")

if __name__ == "__main__":
    main()
