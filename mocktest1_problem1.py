__author__ = 'Kalyan'

max_marks = 25

problem_notes ='''
Write a routine to sort the given list of numbers according to the number
of prime factors it has.

Constraints:
1. 1 and 0 are considered to have 0 factors
2. For negative numbers, the factor count of the corresponding
   positive numbers is considered for sorting
3. Numbers with more factors come before numbers with fewer factors
4. In case of a tie, bigger numbers (numerically) comes first
5. Return a new sorted list of numbers (not-inplace)
6. Refer to the testcase for an example.

Notes:
1. Use the python built in sorting functionality to get this done.
2. Write additional helper routines as required.
3. Assume that input is valid list of numbers.
'''

# assume numbers is a valid list of numbers
import math

def is_prime(n):
    c=0
    for i in range(2,n+1):
        if(n%i==0):
            c=c+1
    if(c==1):
        return True
    else:
        False

def sort_by_factor_count(numbers):
   numbers.sort()
   numbers.reverse()
   count=[]
   r=dict()
   for number in numbers:
       number=abs(number)
       c=0
       if(number==0)|number==1:
           c=0
           count.append(c)
       else:
            if(number==2):
                c=1
            else:
                for i in range(2,number):
                    if(is_prime(i)):
                        if(number%i==0):
                            c=c+1
            count.append(c)
   r=dict(zip(numbers,count))
   print(r)
   v=sorted(r.values())
   v.reverse()
   s=[]
   for y in v:
       for i in r:
          if(r.get(i)==y):
              s.append(i)
              r.pop(i)
              break
   return s



# one basic test given, write more exhaustive tests
def test_sort_by_factor_count():
    # 10 has 2 factors [2,5] , 6 has 2 [2,3], 8 has 1 [2] and 2 has 1 [2], hence the result
    assert [10, 6, 8, 2] == sort_by_factor_count([2, 8, 6, 10])
