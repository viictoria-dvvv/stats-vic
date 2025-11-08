import sys
from fst import FST
from fsmutils import composewords, trace

kENGLISH_TRANS = {
    0: "zero", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
    6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
    11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen",
    20: "twenty", 30: "thirty", 40: "forty", 50: "fifty",
    60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety", 100: "hundred"}

kENGLISH_AND = 'and'

kENGLISH_TEEN = 'teen'


def prepare_input(integer):
    """
    Converts number with <= 3 digits to list of three digit characters,
    padded with zeros on the left if applicable.
    """
    assert isinstance(integer, int) and integer < 1000 and integer >= 0, \
      "Integer out of bounds"
    return list("%03i" % integer)


def english_count():
    """
    Constructs an FST that converts numbers to their English names
    """
    f = FST('english')

    # --- States ---
    f.add_state('start', True)
    f.add_state('hundreds')
    f.add_state('after_hundred')
    f.add_state('tens')
    f.add_state('ones')
    f.add_state('final')

    f.set_final('final')

    # --- Hundreds place ---
    for i in range(10):
        if i == 0:
            # No hundreds (numbers < 100)
            f.add_arc('start', 'tens', [str(i)], [])
        else:
            # e.g. 3 -> "three hundred"
            f.add_arc('start', 'after_hundred', [str(i)],
                      [kENGLISH_TRANS[i], kENGLISH_TRANS[100]])

    # --- Optional "and" after hundred ---
    # We’ll handle both: with “and” and without it
    f.add_arc('after_hundred', 'tens', ['0'], [])
    f.add_arc('after_hundred', 'tens', ['0'], [kENGLISH_AND])
    for i in range(1, 10):
        # Move directly to tens if not zero
        f.add_arc('after_hundred', 'tens', [str(i)], [kENGLISH_AND])

    # --- Tens place ---
    for i in range(10):
        if i == 0:
            f.add_arc('tens', 'ones', [str(i)], [])
        elif i == 1:
            # 10-19 special case handled in 'ones'
            f.add_arc('tens', 'ones', [str(i)], [])
        else:
            # e.g. 2 -> "twenty"
            f.add_arc('tens', 'ones', [str(i)], [kENGLISH_TRANS[i * 10]])

    # --- Ones place ---
    for i in range(10):
        # Handle teens (10–19)
        f.add_arc('ones', 'final', [str(i)], [])
        f.add_arc('ones', 'final', [str(i)], [])

    # Now handle output logic more explicitly
    # Tens = 1 case: 10-19 special mapping
    # We'll handle that by reusing the FST transitions
    # directly in the transduction

    # --- Direct mapping logic for 10-19 and other numbers ---
    for tens in range(10):
        for ones in range(10):
            if tens == 0 and ones == 0:
                # 000 case
                continue
            elif tens == 0:
                # e.g. 005 -> "five"
                f.add_arc('tens', 'final', [str(ones)], [kENGLISH_TRANS[ones]])
            elif tens == 1:
                num = 10 + ones
                if num in kENGLISH_TRANS:
                    f.add_arc('tens', 'final', [str(ones)], [kENGLISH_TRANS[num]])
                else:
                    # fallback teens like sixteen, seventeen
                    f.add_arc('tens', 'final', [str(ones)],
                              [kENGLISH_TRANS[ones] + kENGLISH_TEEN])
            else:
                if ones == 0:
                    f.add_arc('tens', 'final', [str(ones)], [])
                else:
                    f.add_arc('ones', 'final', [str(ones)], [kENGLISH_TRANS[ones]])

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

    f = english_count()
    output = f.transduce(fst_input)
    if output:
        print("{} --> {}".format(string_input, ' '.join(output)))
    else:
        print("Cannot map this number -- check FST definition.")

