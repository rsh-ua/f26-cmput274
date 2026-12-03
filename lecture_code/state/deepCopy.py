from cmput274 import *

def deepcopy(l):
  '''
  deepcopy takes a List l and produces back a full deep copy of that list
           such that all aliasing is broken

  l       - X
  returns - X

  Side Effects: None

  Examples:
    deepcopy([[10, 20], [30, 40]]) -> [[10, 20], [30, 40]]
      but aliasing is broken

  Note... this only works for data types where our only collection that
          may contain lists are other lists... if we have for example
          a tuple that contains lists ([10], [20]) we will not break
          the aliasing of the elements within the copy of the tuple.
          We would need to know more about Python to solve the problem
          100% generally for any collection data type. Basically,
          we would need to know how to ask Python if we HAVE a collection data type
          and how to walk it for any collection data type
  '''
  if type(l) != list:
    return l
  z = l[::]
  x = 0
  while x < len(z):
    z[x] = deepcopy(z[x])
    x = x + 1
  return z
