import sys
from fst import FST
from fsmutils import composewords, trace

kFRENCH_TRANS = {0: "zero", 1: "un", 2: "deux", 3: "trois", 4:
                 "quatre", 5: "cinq", 6: "six", 7: "sept", 8: "huit",
                 9: "neuf", 10: "dix", 11: "onze", 12: "douze", 13:
                 "treize", 14: "quatorze", 15: "quinze", 16: "seize",
                 20: "vingt", 30: "trente", 40: "quarante", 50:
                 "cinquante", 60: "soixante", 100: "cent"}

kFRENCH_AND = 'et'


def prepare_input(integer):
    """
    Converts number with <= 3 digits to list of three digit characters,
    padded with zeros on the left if applicable.
    """
    assert isinstance(integer, int) and integer < 1000 and integer >= 0, \
      "Integer out of bounds"
    return list("%03i" % integer)


def french_count():
    """
    Constructs an FST that converts numbers to their French names
    """
    f = FST('french')

    f.add_state('start')
    f.initial_state = 'start'

    for ii in range(10):
        f.add_arc('start', 'start', str(ii), [kFRENCH_TRANS[ii]])

    f.set_final('start')

    return f


if __name__ == '__main__':
    string_input = input("Enter an integer between 0 and 999: ")
    try:
        integer_input = int(string_input)
    except ValueError:
        print("Not an integer.")
        sys.exit()

    try:
        fst_input = prepare_input(integer_input)
    except AssertionError:
        print("Integer out of bounds.")
        sys.exit()

    f = french_count()
    # trace(f, fst_input)  # uncomment for debugging
    output = f.transduce(fst_input)
    if output:
        print("{} --> {}".format(string_input, ' '.join(output)))
    else:
        print("Cannot map this number -- check FST definition.")
