# A Location:
# - (str, Nat)
# The str represents an airport code, aka "YEG", "YKF", "YYZ"
# The Nat represents the number of gates at that airport

# A Plane is a
# - (str, Nat, Bool, Nat, Location)
# The str is a string representing model of plane, e.g. "737"
# The Nat represents OUR unique ID for that plane
# The Bool represents whether or not that plane has an interior for a business class
# The second Nat represents the number of seats

'''
What can we do with a plane?
We can retool a plane (redo its interior) to add/remove a business class
and change the number of seats
'''

def retool(plane, bus, numSeats):
  return (plane[0], plane[1], bus, numSeats, plane[4])

def fly(plane, location):
  return plane[0:4] + (location,)

