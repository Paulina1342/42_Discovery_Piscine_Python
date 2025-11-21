#!/usr/bin/env python3

x = input("Give me a number: ")

x = float(x)

if  x.is_integer() is True: print("This number is an integer.")

if  x.is_integer() is False: print("This number is a decimal.")
