#!/bin/python3

import math
import os
import random
import re
import sys


#chatgpt solution:
if __name__ == '__main__':
    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())
        num = n
        i = 2

        while i * i <= num:
            while num % i == 0:
                num //= i
            i += 1

        # remaining num is the largest prime factor
        print(num)


# for finding the largest prime number of n, we know that number could not be large than (underroot of n)
