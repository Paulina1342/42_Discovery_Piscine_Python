#!/usr/bin/env python3

import sys

args = sys.argv[1:]

updated = []

if len(args) <1:
  print ("none")

for words in args: 
  if words.find("ism") == -1:
    updated.append(words + "ism")

for item in updated:     
  print (item)





