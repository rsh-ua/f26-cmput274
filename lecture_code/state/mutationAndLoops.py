

def main():
  l = ["apple", "banana", "foo", "bagel", "boggle", "boots", "anchovy", "cow", "triangle"]
  i = 0
  while i < len(l):
    if l[i][0] == "b":
      l.pop(i)
    else:
      i = i + 1
  print(l)
  l = [1, 2, 3]
  for x in l:
    l = l + [x*4]
  print(l)
  l = [1, 2, 3]
  for x in l:
    l.append(x*4)
    print(l)
  l = ["apple", "banana", "foo", "bagel", "boggle", "boots", "anchovy", "cow", "triangle"]
  # Remove all the elements of l that start with 'b'
  # Be VERY careful mutating a collection you are iterating over... in fact
  # prefer to avoid it altogether
  for i in range(len(l)): #range(len(l)) -> (0, 1, 2, 3, 4, 5, 6, 7, 8)
    # this crashes... why?
    if l[i][0] == "b":
      l.pop(i)
      # When we pop our elements our list (first "banana") our list is mutated.
      # after calling l.pop(1)
      # ["apple", "foo", "bagel", "boggle", "boots", "anchovy", "cow", "triangle"]
      # the next iteration i is 2, and we check "bagel", we find it offensive and
      # remove it. So we call l.pop(2)
      # our list is now ["apple", "foo", "boggle", "boots", "anchovy", "cow", "triangle"]
      # our loop begins again, updating i to 3....
      # l[3] would now be "boots"
    print(l)
  print(l)

if __name__ == "__main__":
  main()
