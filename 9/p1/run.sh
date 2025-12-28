#!/usr/bin/bash

set -xe
gcc main.c
cat test.txt | ./a.out
rm a.out
