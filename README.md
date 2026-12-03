# Token Frequency Analyzer

Linear-time tokenizer and word-frequency counter for large text files, plus a common-token comparison of two files.

**Write-up and live demo:** https://steb.inc/projects/token-frequency-analyzer

## About

Part A streams a text file, splits it into lowercase alphanumeric tokens in O(n), and prints token frequencies sorted by count. Part B reports how many tokens two files have in common. Paste any text below and run Part A on it.

## Highlights

- Streaming tokenizer, O(n) in input size
- Frequency map sorted by count then token
- Set intersection for common tokens

## Tech

Python · Tokenization

## Run it

```bash
python PartA.py file.txt
python PartB.py a.txt b.txt
```

## Credits

Author: Youssef Dessouky.

---

Built at UC Irvine (2025).
