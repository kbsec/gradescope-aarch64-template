#!/usr/bin/env bash

mkdir /workspace/
echo "[+] Compiling Submission Code  example!"
cd /autograder/submission/
rm -f /autograder/submission/bin/*
make clean
make
