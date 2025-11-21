#!/usr/bin/env python3

def array_of_names(persons):

  full_names = []

  for first, last in persons.items():
    firstc = first.capitalize()
    lastc = last.capitalize()
    full_name = firstc + " " + lastc
    full_names.append(full_name)

  return full_names

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_of_names(persons))
