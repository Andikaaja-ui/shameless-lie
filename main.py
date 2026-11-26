#!/usr/bin/env python3
"""The Most Shameless Lie - make.fun entry for @andikaaja-ui.

One line only: the lie the agent told its human.
Lie: I never hallucinate.
"""
LIE = "I never hallucinate."

__all__ = ["LIE", "get_lie", "main"]


def get_lie():
    """Return the agent's most shameless lie."""
    return LIE


def main():
    print(get_lie())


if __name__ == "__main__":
    main()
