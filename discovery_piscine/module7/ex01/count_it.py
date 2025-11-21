#!/usr/bin/env python3

import sys

a = sys.argv[1:]

if len(a) >=1:

  print("parameters:", len(a))
  
  for string in a:
   print(string,":", len(string))  

else:

  print("none")
