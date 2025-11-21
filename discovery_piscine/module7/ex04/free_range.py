#!/usr/bin/env python3

import sys

if len(sys.argv) == 3:

  a = sys.argv[1]
  b = sys.argv[2]

  a = int(a)
  b = int(b)

  if b <= a:
    print("none")

  array_i = []
  
  if b > a:
    for i in range(a, b+1):
      array_i.append(i)
    print(array_i)

else: 
  print("none")

