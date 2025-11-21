#!/usr/bin/env python3

import sys

if len(sys.argv) >1:

  a = sys.argv[1]
  b = input("What was the parameter? ")
  
  if a == b: print("Good job!")
  if a != b: print("Nope, sorry...")

else: 

  print ("none")

