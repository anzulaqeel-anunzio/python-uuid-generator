# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from generator.core import UuidGenerator

def main():
    parser = argparse.ArgumentParser(description="UUID Generator")
    parser.add_argument("--version", "-v", type=int, default=4, choices=[1, 4], help="UUID Version (1 or 4, default: 4)")
    parser.add_argument("--count", "-c", type=int, default=1, help="Number of UUIDs to generate")
    parser.add_argument("--output", "-o", help="Output file")
    
    args = parser.parse_args()

    try:
        uuids = UuidGenerator.generate(args.version, args.count)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

    output_str = "\n".join(uuids)

    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(output_str + "\n")
            print(f"Generated {args.count} UUID(s) to {args.output}")
        except Exception as e:
            print(f"Error writing output: {e}")
            sys.exit(1)
    else:
        print(output_str)

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
