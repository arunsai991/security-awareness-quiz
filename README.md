# Security Awareness Quiz

An offline, beginner-friendly multiple-choice quiz about everyday security habits.
It uses only the Python 3 standard library.

## Setup and use

Install Python 3 if it is not already available, then run this from the project
directory:

```sh
python3 quiz.py
```

Choose an answer by entering its number. Invalid or out-of-range answers are
rejected and can be retried. The quiz explains each answer and shows your score
when it is complete.

Example:

```text
Security Awareness Quiz
Choose the best answer for each question. No personal information is needed.

1. What is a useful reason to use a password manager?
  1. It can create and store a different strong password for each account.
  ...
Your answer (1-4): 1
Correct!
Explanation: Unique passwords limit the damage if one account is compromised.
...
Your score: 5/5
```

## Tests

Run the tests with Python's built-in unittest module:

```sh
python3 -m unittest -v
```

## Limitations and privacy

This is a small learning quiz, not professional security advice or a security
assessment. It does not collect credentials or personal data, access or scan
systems, use real links, or make network calls. It only reads the answer you
enter in the terminal.

## Project note

This code was generated with GitHub Copilot as an AI-assisted learning project.
Review and adapt it as a learning exercise.
