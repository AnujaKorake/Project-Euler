#!/bin/python3

import math
import os
import random
import re
import sys

if __name__ == '__main__':
    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())
        
        f = 1
        s = 2
        su = 2
        
        while True:
            th = f + s      # generate next number first
            
            if th >= n:    # correct stopping condition
                break

            f = s
            s = th

            if th % 2 == 0:
                su += th

        print(su)