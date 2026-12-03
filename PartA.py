import sys
from typing import List, Dict

ALLOWED_SEPARATORS = {"\t", " ", " - ", " = ", " > ", " -> ", " => "}


class TokenFrequency:
    """
    A class that handles tokenization and frequency counting using dunder methods.
    Provides a clean interface with O(n) time complexity.
    """

    def __init__(self, filepath: str):
        """
        Initialize with a file path.

        Time: O(1)
        Space: O(1)
        """
        self.filepath = filepath
        self._tokens = None
        self._frequencies = None

    def __iter__(self):
        """
        Time: O(n) where n is total characters in file
        Space: O(1) per iteration (streaming)
        """
        try:
            with open(self.filepath, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    for token in self._extract_tokens_from_line(line):
                        yield token
        except FileNotFoundError:
            raise
        except Exception as e:
            raise IOError(f"Error reading file: {e}") from e

    def __len__(self):
        """
        Return the number of unique tokens.

        Time: O(n) amortized (computed once, cached)
        Space: O(n) where n is unique tokens
        """
        if self._frequencies is None:
            self._compute_frequencies()
        return len(self._frequencies)

    def __getitem__(self, token: str):
        """
        Enable dictionary-like access to token frequencies.
        Usage: freq_obj['token'] returns the count.

        Time: O(1) average case for hash lookup
        Space: O(1)
        """
        if self._frequencies is None:
            self._compute_frequencies()
        return self._frequencies.get(token.lower(), 0)

    def __contains__(self, token: str):
        """
        Enable 'in' operator to check if token exists.
        Usage: 'hello' in freq_obj

        Time: O(1) average case for hash lookup
        Space: O(1)
        """
        if self._frequencies is None:
            self._compute_frequencies()
        return token.lower() in self._frequencies

    def __repr__(self):
        """
        String representation for debugging.

        Time: O(1)
        Space: O(1)
        """
        if self._frequencies is None:
            return f"TokenFrequency('{self.filepath}', unprocessed)"
        return f"TokenFrequency('{self.filepath}', {len(self._frequencies)} unique tokens)"

    @staticmethod
    def _extract_tokens_from_line(line: str) -> List[str]:
        """
        Extract tokens from a single line.
        Completely discards any token that contains at least one non-ASCII character.

        Time: O(n) where n is line length
        Space: O(n) where n is number of tokens in line
        """
        tokens = []
        current_token = []
        has_non_ascii = False

        for char in line:
            if char.isalnum():
                if ord(char) >= 128:
                    has_non_ascii = True
                current_token.append(char.lower())
            else:
                if current_token and not has_non_ascii:
                    tokens.append(''.join(current_token))
                current_token = []
                has_non_ascii = False

        if current_token and not has_non_ascii:
            tokens.append(''.join(current_token))

        return tokens

    def _compute_frequencies(self):
        """
        Compute frequencies using iteration.

        Time: O(n) where n is total tokens
        Space: O(n) where n is unique tokens
        """
        self._frequencies = {}
        for token in self:
            self._frequencies[token] = self._frequencies.get(token, 0) + 1

    def get_sorted_frequencies(self) -> List[tuple]:
        """
        Return frequencies sorted by:
        1. Descending frequency (primary)
        2. Ascending token (secondary, for ties)

        Time: O(n log n) where n is unique tokens
        Space: O(n) for sorted list
        """
        if self._frequencies is None:
            self._compute_frequencies()

        return sorted(self._frequencies.items(), key=lambda x: (-x[1], x[0]))


def tokenize(filepath: str) -> List[str]:
    """
    Part A.1: Tokenize the file and return a list of tokens.

    Args:
        filepath: Path to the text file

    Returns:
        List of lowercase alphanumeric tokens

    Time: O(n) where n is total characters in file
    Space: O(n) where n is total tokens
    """
    tf = TokenFrequency(filepath)
    return list(tf)


def computeWordFrequencies(tokens: List[str]) -> Dict[str, int]:
    """
    Count token frequencies without using collections.Counter.

    Time: O(n) where n is total tokens
    Space: O(n) where n is unique tokens
    """
    frequencies = {}
    for token in tokens:
        frequencies[token] = frequencies.get(token, 0) + 1
    return frequencies


def print_frequencies(frequencies: Dict[str, int], separator: str = '\t'):
    """
    Print frequencies in descending order.

    Time: O(n log n) where n is unique tokens (for sorting)
    Space: O(n) for sorted items list
    """
    if separator not in ALLOWED_SEPARATORS:
        separator = '\t'

    sorted_items = sorted(frequencies.items(), key=lambda x: (-x[1], x[0]))

    for token, freq in sorted_items:
        print(f"{token}{separator}{freq}")


def main():
    """
    Time: O(n log n) where n is file size for tokenization, n is unique tokens for sorting
          - O(n) for tokenization and frequency counting
          - O(n log n) for sorting
    Space: O(n) where n is unique tokens
    """
    if len(sys.argv) < 2:
        print("Usage: python PartA.py <filepath> [separator]", file=sys.stderr)
        print("  separator: optional, defaults to tab (\\t)", file=sys.stderr)
        print(f"  Allowed separators: {', '.join(repr(s) for s in sorted(ALLOWED_SEPARATORS))}", file=sys.stderr)
        print("  Example: python PartA.py book.txt", file=sys.stderr)
        print("  Example: python PartA.py book.txt ' -> '", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    separator = sys.argv[2] if len(sys.argv) > 2 else '\t'

    try:
        tf = TokenFrequency(filepath)
        sorted_freq = tf.get_sorted_frequencies()

        frequencies = dict(sorted_freq)

        print_frequencies(frequencies, separator)
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.", file=sys.stderr)
        sys.exit(1)
    except IOError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()