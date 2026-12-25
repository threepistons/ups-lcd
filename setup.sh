#!/bin/sh

python3 -m venv .

bin/pip3 install -r requirements.txt

echo "Run the script with"
echo "  bin/python3 ups-lcd.py"
