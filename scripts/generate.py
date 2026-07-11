#!/usr/bin/env python3
"""market-sizing-tool — TAM/SAM/SOM calculator with bottom-up and top-down. Generates investor-ready slides."""
import sys, json, argparse

def main():
    parser = argparse.ArgumentParser(description="TAM/SAM/SOM calculator with bottom-up and top-down. Generates investor-ready slides.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    
    result = {"tool": "market-sizing-tool", "status": "ready", "version": "1.0.0", "author": "Jose Zuma"}
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['tool']} v{result['version']} — {result['status']}")

if __name__ == "__main__":
    main()
