import sys
from typing import Set
from PartA import TokenFrequency


def get_unique_tokens(filepath: str) -> Set[str]:
    """
    Extract unique tokens from a file using streaming.

    Time: O(n) where n is total characters in file
    Space: O(m) where m is unique tokens in file
    """
    unique_tokens = set()
    tf = TokenFrequency(filepath)

    for token in tf:
        unique_tokens.add(token)

    return unique_tokens


def compute_intersection(file1: str, file2: str) -> int:
    """
    Compute the number of common tokens between two files.

    Time: O(n + m) where n, m are characters in file1, file2
    Space: O(u + v) where u, v are unique tokens in file1, file2
    """
    tokens1 = get_unique_tokens(file1)
    tokens2 = get_unique_tokens(file2)

    common_tokens = tokens1 & tokens2

    return len(common_tokens)


def main():
    """
    Time: O(n + m) where n, m are file sizes
    Space: O(u + v) where u, v are unique tokens
    """
    if len(sys.argv) != 3:
        print("Usage: python PartB.py <file1> <file2>", file=sys.stderr)
        print("  Outputs the number of common tokens between two files", file=sys.stderr)
        sys.exit(1)

    file1 = sys.argv[1]
    file2 = sys.argv[2]

    try:
        common_count = compute_intersection(file1, file2)

        print(common_count)

    except FileNotFoundError as e:
        print(f"Error: File not found - {e}", file=sys.stderr)
        sys.exit(1)
    except IOError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()