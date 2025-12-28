#!/usr/bin/bash

set -xe
cat in.txt | python3 main.py 142
cat test.txt | python3 main.py 16
