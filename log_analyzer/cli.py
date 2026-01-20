from log_analyzer.logObject import *
from log_analyzer.logListObject import *
from log_analyzer.logParse import *
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(
        description="Format Log Files"
    )


    # Input 
    parser.add_argument(
        "input",
        nargs="?",
        type=argparse.FileType("r"),
        default=sys.stdin,
        help="Input log file (defaults to stdin)",
    )

    # Output
    parser.add_argument(
        "-o",
        "--output",
        type=argparse.FileType("w"),
        default=sys.stdout,
        help="Output file (defaults to stdout)",
    )

    # Run Function
    args = parser.parse_args()
    formatted_text = FormatLogs(args.input.read())
    
    args.output.write(formatted_text)


if __name__ == "__main__":
    main()