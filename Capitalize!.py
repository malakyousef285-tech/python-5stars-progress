import math
import os
import random
import re
import sys

# Complete the solve function below.
def solve(s):
        return re.sub(r'(\b[a-zA-Z])', lambda x: x.group(1).upper(), s)

if __name__ == '__main__':