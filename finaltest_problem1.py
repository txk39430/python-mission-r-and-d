__author__ = 'Kalyan'

max_marks = 25

problem_notes = '''
This is a simple text transformation problem. 

Some definitions:

Mirror:
We define mirror of a letter as the corresponding letter from the end in the alphabet. For e.g. 'z' is mirror of 'a', 
'y' is mirror of 'b'.

Similarly we define mirror of a digit. 9 is mirror of 0, 8 is mirror of 1 etc. So mirror of "25" is "74"
Mirrored word is formed by mirroring all its letters and digits. For e.g. mirror of "bac1" is "yzx8".

Ordinal score:
Ordinal score of a word is sum of ordinals of its characters. (The ord builtin is useful here).

Problem: 

Rearrange the sentence by:

1. mirror each of the words (as defined above)
2. sort the mirrored words by their ordinal scores in ascending order (defined below). In case of a tie, the word which 
comes LATER in the original sentence takes precedence. 


Notes:
1. Maintain case.
2. Any punctuation or special chars in the words/sentence must be removed.
3. You can assume that words are separated by spaces. The final sentence should be 
   separated by spaces as well.
4. You are free to create additional helper routines.
5. raise TypeError if sentence is not a string.

'''

def transform(sentence):
    if type(sentence).__name__ != "str":
        raise TypeError
    n = len(sentence)
    t = sentence[:]
    reverseAlphabet = "zyxwvutsrqponmlkjihgfedcba"
    reverseAlphabet2="ZYXWVUTSRQPONMLKJIHGFEDCBA"
    reverseAlphabet3="9876543210"
    answer = ""
    for i in range(0,n):
        if sentence[i].islower():
            answer = (answer +
                  reverseAlphabet[ord(sentence[i]) - ord('a')]);
        elif sentence[i].isupper():
            answer = (answer +
                      reverseAlphabet2[ord(sentence[i]) - ord('A')]);
        elif sentence[i].isdigit():
            answer = (answer +
                      reverseAlphabet3[ord(sentence[i]) - ord('0')]);
        elif sentence[i]==" ":
            answer=answer+" "
        else:
            answer=answer
    return answer

def test_transform():
    assert "Z a" == transform("A z")
    assert "25" == transform("74")
    assert "Z a87"== transform("A z12.")
    assert "bac1" == transform("yzx8")
    assert "2Z8 0" == transform("7*A1 .9")
