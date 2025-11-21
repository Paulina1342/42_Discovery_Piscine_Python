#!/usr/bin/env python3

import sys
import re

if len(sys.argv[1:]) != 1:
  print("none")

else: 

  for parameter in sys.argv[1:]:
  
    find = re.findall(r'z', parameter)
    if len(find) == 0:
      print ("none") 
    else:
      print ("".join(find))
  
  
