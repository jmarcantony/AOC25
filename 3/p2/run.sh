#!/usr/bin/bash

set -xe
gcc main.c
cat in.txt | ./a.out
rm a.out
