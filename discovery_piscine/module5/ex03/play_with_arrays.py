#!/usr/bin/env python3

values = [2, 8, 9, 48, 8, 22, -12, 2]

print (values)

updated_values = set()

for v in values:
  
  if v > 5: 
  
    updated_values.add(v + 2)

print(updated_values)

