"""
Main entry point for the CourtVision application.
"""

import sys
from typing import Optional


def main(args: Optional[list] = None) -> int:
    """
    Main function for the CourtVision application.
    
    Args:
        args: Command line arguments (defaults to sys.argv[1:])
        
    Returns:
        Exit code (0 for success, non-zero for error)
    """
    if args is None:
        args = sys.argv[1:]
    
    print("Welcome to CourtVision!")
    print(f"Arguments received: {args}")
    
    # TODO: Add your main application logic here
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
