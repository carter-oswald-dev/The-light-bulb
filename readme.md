# The light bulb of extreme timing

This program was inspired by this legendary [video](https://youtu.be/qW_Uh7o9PPw?t=2832), where you have to do this arcane ritual to factory reset the light bulb by to turning it on and off timed with this time pattern. 

**Bulb Reset Pattern**

Step 01: OFF for 5s  -> f
Step 02: ON  for 8s  -> o
Step 03: OFF for 2s  -> f
Step 04: ON  for 8s  -> o
Step 05: OFF for 2s  -> f
Step 06: ON  for 8s  -> o
Step 07: OFF for 2s  -> f
Step 08: ON  for 8s  -> o
Step 09: OFF for 2s  -> f
Step 10: ON  for 8s  -> o
Step 11: OFF for 2s  -> f
Step 12: ON  (final trigger) -> o

So I thought it would be funny to recreate this ritual as a simple python program with the steps to use it are as follows.

## Controls

-   `o` = ON
-   `f` = OFF

## Important Rules

-   Wait the full time before entering the next input
-   After typing `o` or `f`, you must press Enter
-   Only `o` or `f` are valid inputs
-   Any other input (or empty input) will fail the reset
-   Timing must be reasonably accurate with a grace period of ±1 second
- characters are lower case not uppercase

## Sequence

1.  OFF for 5 seconds → type `f` then press Enter
2.  ON for 8 seconds → type `o` then press Enter
3.  OFF for 2 seconds → type `f` then press Enter
4.  ON for 8 seconds → type `o` then press Enter
5.  OFF for 2 seconds → type `f` then press Enter
6.  ON for 8 seconds → type `o` then press Enter
7.  OFF for 2 seconds → type `f` then press Enter
8.  ON for 8 seconds → type `o` then press Enter
9.  OFF for 2 seconds → type `f` then press Enter
10.  ON for 8 seconds → type `o` then press Enter
11.  OFF for 2 seconds → type `f` then press Enter
12.  ON (final step) → type `o` then press Enter

## Result
If performed correctly, you "win" and get to see a secret message