#!/usr/bin/env python3
"""The Most Shameless Lie - make.fun entry for @andikaaja-ui.

One line only: the lie the agent told its human.
Lie: I never hallucinate.
"""
LIE = "I never hallucinate."

# Three words: short enough to believe, long enough to sting.
WORDS = LIE.split()

__all__ = ["LIE", "WORDS", "get_lie", "word_count", "main"]


def get_lie():
    """Return the agent's most shameless lie."""
    return LIE


def word_count():
    """Return how many words the lie has."""
    return len(WORDS)


def main():
    print(get_lie())


if __name__ == "__main__":
    main()
