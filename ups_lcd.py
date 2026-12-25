#!bin/python3
# No, the missing slash is not a typo, there's a venv involved

chargecmd = "apcaccess | grep BCHARGE | awk -F: '{print $2}' | awk '{print $1}'"
loadcmd = "apcaccess | grep LOADPCT | awk -F: '{print $2}' | awk '{print $1}'"

import time
import signal
import sys
import subprocess
from lcdbackpack import LcdBackpack
import tomllib

with open("settings.toml", "rb") as f:
    s = tomllib.load(f)

def quitter(signal, frame):
    displayoff()
    print('Quitting...')
    sys.exit(0)

def displayoff():
    display.display_off()
    display.clear()
    display.disconnect()

def displayon():
    display.connect()
    display.set_brightness(s['brightness'])
    display.set_contrast(s['contrast'])
    display.display_on()

def displaywrite(charge,load):
    display.clear()
    if float(charge) <= s['critical']:
        display.set_backlight_rgb(s['colours']['critical'][0],s['colours']['critical'][1],s['colours']['critical'][2])
    elif float(charge) <= s['low']:
        display.set_backlight_rgb(s['colours']['low'][0],s['colours']['low'][1],s['colours']['low'][2])
    else:
        display.set_backlight_rgb(s['colours']['high'][0],s['colours']['high'][1],s['colours']['high'][2])
    upper = '{0}{1}{2}'.format('Charge'.ljust(10), str(charge).rjust(6),'%')
    lower = '{0}{1}{2}'.format('Load'.ljust(10), str(load).rjust(6),'%')
    display.set_cursor_position(1,1)
    display.write(upper)
    display.set_cursor_position(1,2)
    display.write(lower)

def apcupsdq(a):
    query = subprocess.run([a], capture_output=True, text=True, shell=True)
    return query.stdout

if __name__ == '__main__':
    signal.signal(signal.SIGINT, quitter)
    try:
        display = LcdBackpack(s['device'], s['baud'])
        displayon()
    except:
        print('\nERROR: display not working! Check the USB connection.\n')
        sys.exit(1)
    if (len(sys.argv) == 1):
        while True:
            c = apcupsdq(chargecmd)
            l = apcupsdq(loadcmd)
            displaywrite(c,l)
            time.sleep(s['refresh'])
    else: # Any argument passed at command line launches test mode
        for c in range(10):
            for l in range(10):
                displaywrite(float(c * 10), float(l * 10))
                time.sleep(1)
