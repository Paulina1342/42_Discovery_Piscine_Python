#!/usr/bin/env python3

import sys

args = sys.argv[1:]

def shrink(text):
  print(text[:8])

def enlarge(text):
  while len(text) < 8:
    text += "Z"
  print(text)

for arg in args:

  string = len(arg)

  if string > 8:
    shrink(arg)

  if string < 8:
    enlarge(arg)

  if string == 8:
    print(arg)

if len(sys.argv) == 1:
  print("none")
