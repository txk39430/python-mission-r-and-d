__author__ = 'Kalyan'

notes = '''
 This problem will require you to put together many things you have learnt
 in earlier units to solve a problem.

 In particular you will use functions, nested functions, file i/o, functions, lists, dicts, iterators, generators,
 comprehensions,  sorting etc.

 Read the constraints carefully and account for all of them. This is slightly
 bigger than problems you have seen so far, so decompose it to smaller problems
 and solve and test them independently and finally put them together.

 Write subroutines which solve specific subproblems and test them independently instead of writing one big
 mammoth function.

 Do not modify the input file, the same constraints for processing input hold as for unit6_assignment_02
'''

problem = '''
 Given an input file of words (mixed case). Group those words into anagram groups and write them
 into the destination file so that words in larger anagram groups come before words in smaller anagram sets.

 With in an anagram group, order them in case insensitive ascending sorting order.

 If 2 anagram groups have same count, then set with smaller starting word comes first.

 For e.g. if source contains (ant, Tan, cat, TAC, Act, bat, Tab), the anagram groups are (ant, Tan), (bat, Tab)
 and (Act, cat, TAC) and destination should contain Act, cat, TAC, ant, Tan, bat, Tab (one word in each line).
 the (ant, Tan) set comes before (bat, Tab) as ant < bat.

 At first sight, this looks like a big problem, but you can decompose into smaller problems and crack each one.

 source - file containing words, one word per line, some words may be capitalized, some may not be.
 - read words from the source file.
 - group them into anagrams. how?
 - sort each group in a case insensitive manner
 - sort these groups by length (desc) and in case of tie, the first word of each group
 - write out these groups into destination
'''

import unit6utils
import string
def is_anagram(first,second):
    if(len(first)!=len(second)):
        return False
    else:
        first=list(first.lower())
        second=list(second.lower())
        for i in first:
            if i in second:
                second.remove(i)
        if(len(second)==0):
            return True
        else:
            return False


def anagram(first,res,temp):
    sub_group=[]
    sub_group.append(first)
    temp.remove(first)
    for second in res:
        if(second in temp):
            if(is_anagram(first,second)):
               sub_group.append(second)
               temp.remove(second)
    return sub_group



def anagram_grouping(res):
    temp=res[:]
    t=[]
    group=[]
    for i in res:
        if i in temp:
            group.append(anagram(i,res,temp))
    for i in temp:
        t.append(i)
        group.append(t)
        t=[]
    #print(group)
    return group
def f(a):
    return a[0].lower()
def anagram_sort(source, destination):
    f1=open(source,"rt")
    f2=open(destination,"wt")
    res=[]
    while True:
        line = f1.readline()
        if not line:
            break
        l = line.split()
        if ('#' in l or l == []):
            continue
        else:
            res.extend(l)
        print(res)
    group=anagram_grouping(res)
    for i in group:
        i.sort(key=str.lower)
    group.sort(key=f,reverse=False)
    #print(group)
    group.sort(key=len,reverse=True)
    #print(group)
    for i in group:
        for j in i:
            f2.write(j+"\n")

def test_anagram_sort():
    source = unit6utils.get_input_file("unit6_testinput_03.txt")
    expected = unit6utils.get_input_file("unit6_expectedoutput_03.txt")
    destination = unit6utils.get_temp_file("unit6_output_03.txt")
    anagram_sort(source, destination)
    result = [word.strip() for word in open(destination)]
    expected = [word.strip() for word in open(expected)]
    assert expected == result
