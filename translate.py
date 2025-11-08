from english_count import english_count
from french_count import french_count
# from english_count import prepare_input
from fsmutils import composewords

import sys

eng = english_count()
fr = french_count()

einv = eng.inverted()
finv = fr.inverted()


def e2f(eng_num):
    """
    Input: string of words representing English number name
    Output: number name translated into French
    """
    return ""


def f2e(fr_num):
    """
    Input: string of words representing French number name
    Output: number name translated into English
    """
    return ""


if __name__ == '__main__':
    direction = None
    if len(sys.argv) < 2:
        print("Not enough arguments: required first argument e2f or f2e")
    elif sys.argv[1] not in ['e2f', 'f2e']:
        print("Improperly specified translation direction (e2f or f2e)")
    else:
        direction = sys.argv[1]

    if len(sys.argv) > 2:
        input = ' '.join(sys.argv[2:])
    elif direction:
        input = input("number to be translated (" + direction + "): ")

    if direction == 'e2f':
        output = e2f(input)
    elif direction == 'f2e':
        output = f2e(input)

    if output:
        print("{} --> {}".format(input, output))
