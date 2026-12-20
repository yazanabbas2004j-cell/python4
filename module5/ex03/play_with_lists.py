#!/usr/bin/env python3
list = [2, 8, 9, 48, 8, 22, -12, 2]
New_list = set([(x + 2) for x in list if x > 5])
print("Original list :", list )
print("New list :     ",set(New_list))

