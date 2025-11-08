from fst import FST
import string
import sys
from fsmutils import composechars, trace


def letters_to_numbers():
    """
    Create an FST that converts letters to numbers as specified by
    the soundex algorithm
    """

    # Create FST, create states, set initial state, set final states
    f1 = FST('soundex-generate')

    # --- States ---
    f1.add_state('start')  
    f1.add_state('first') 
    f1.add_state('next')
    for n in '123456':
        f1.add_state(f'last{n}')

    f1.initial_state = 'start'
    f1.set_final('first')
    f1.set_final('next')
    for n in '123456':
        f1.set_final(f'last{n}')

    # retain first letter
    for c in string.ascii_letters:
        f1.add_arc('start', 'first', c, c)

    # ignore vowels/ignored letters
    ignored = 'aehiouwyAEHIOUWY'
    # from first to next
    for c in ignored:
        f1.add_arc('first', 'next', c, ())
    # from next to stay in next
    for c in ignored:
        f1.add_arc('next', 'next', c, ())
    # from lastX to stay in same lastX
    for n in '123456':
        for c in ignored:
            f1.add_arc(f'last{n}', f'last{n}', c, ())

    # map letters to digits using supression
    mapping = {
        '1': 'bfpvBFPV',
        '2': 'cgjkqsxzCGJKQSXZ',
        '3': 'dtDT',
        '4': 'lL',
        '5': 'mnMN',
        '6': 'rR'
    }

    # from first or next to first occurrence of digit
    for number, letters in mapping.items():
        for c in letters:
            f1.add_arc('first', f'last{number}', c, number)
            f1.add_arc('next', f'last{number}', c, number)

    # lastx states, output new digits
    for n in '123456':
        for number, letters in mapping.items():
            for c in letters:
                if number == n:
                    # suppress same number
                    f1.add_arc(f'last{n}', f'last{n}', c, ())
                else:
                    # different number tp output new digit, move to last state
                    f1.add_arc(f'last{n}', f'last{number}', c, number)

    return f1

def truncate_to_three_digits():
    """
    Create an FST that truncates a soundex string to three digits
    """

    f2 = FST('soundex-truncate')

    # start = first letter, d1/d2/d3 = digits counted
    f2.add_state('start')
    f2.add_state('d1')
    f2.add_state('d2')
    f2.add_state('d3')

    # keep 'd3' as final
    f2.initial_state = 'start'
    f2.set_final('d1')
    f2.set_final('d2')
    f2.set_final('d3')

    # pass unchanged from any state
    for state in ['start', 'd1', 'd2', 'd3']:
        for letter in string.ascii_letters:
            f2.add_arc(state, state, letter, letter)

    # transition for 1st digit
    for n in '123456':
        f2.add_arc('start', 'd1', n, n)
    # transition for 2nd digit
    for n in '123456':
        f2.add_arc('d1', 'd2', n, n)
    # transition for 3rd digit
    for n in '123456':
        f2.add_arc('d2', 'd3', n, n)
    # after 3rd digit ignore all
    for n in '123456':
        f2.add_arc('d3', 'd3', n, ())

    return f2


def add_zero_padding():
    """
    Create an FST that pads a Soundex string to 3 digits using zeros
    """

    f3 = FST('soundex-pad-zero')

    # states
    f3.add_state('start') 
    f3.add_state('d1')  
    f3.add_state('d2') 
    f3.add_state('d3')  
    f3.add_state('pad')  

    f3.initial_state = 'start'
    f3.set_final('d3') 
    f3.set_final('pad') 

    # through unchanged letters
    for state in ['start', 'd1', 'd2', 'd3']:
        for c in string.ascii_letters:
            f3.add_arc(state, state, c, c)

    # digit transitions
    for n in '123456':
        f3.add_arc('start', 'd1', n, n)
        f3.add_arc('d1', 'd2', n, n)
        f3.add_arc('d2', 'd3', n, n)
        f3.add_arc('d3', 'd3', n, n)

    # trigger these once input ends to add zeros
    f3.add_arc('d1', 'pad', '', '00')  # 2 0s if 1 digit
    f3.add_arc('d2', 'pad', '', '0')   # 1 0 if 2 digits

    return f3


if __name__ == '__main__':
    f1 = letters_to_numbers()
    f2 = truncate_to_three_digits()
    f3 = add_zero_padding()

    # trace(f1, tuple("Jurafsky"))
    # print(''.join(f1.transduce("Jurafsky")))
    # import sys; sys.exit()

    user_input = input('Word to convert: ').strip()
    if user_input:
        # out1 = f1.transduce(tuple(user_input))
        # out2 = f1.transduce(out1)
        # out3 = f1.transduce(out2)
        # print(userinput, out1, out2, out3)
        print("%s -> %s" % (user_input, composechars(tuple(user_input), f1, f2, f3)))


# troubleshooting
    #intermediate1 = f1.transduce(tuple("Jurafsky"))
    #print("After step 1-3:", ''.join(intermediate1))
    #intermediate2 = f2.transduce(intermediate1)
    #print("After truncation:", ''.join(intermediate2))
    #final_output = f3.transduce(intermediate2)
    #print("Final output:", ''.join(final_output))
