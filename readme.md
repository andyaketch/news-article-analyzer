# News Article Analyzer

A simple Python script that runs basic text analysis on a news article.

## What it does

- Counts how many times a specific word appears
- Finds the most common word
- Calculates the average word length
- Counts the paragraphs
- Counts the sentences

## Files

- `pythonAssessment.py`: the main script
- `news_article.txt`: the news article to analyze

## How to run

1. Make sure Python 3 is installed.
2. Put `news_article.txt` in the same folder as the script.
3. Run this in the terminal:

   python pythonAssessment.py

4. Type a word when prompted to see how many times it appears. Answer `yes` to search another word, or `no` to see the rest of the results.

## Edge cases

- Word not found: returns `0`
- Empty text for most common word: returns `None`
- Empty text for average word length: returns `0`
- Empty text for paragraphs or sentences: returns `1`