import time
import os
import platform

def clear_screen():
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

total_seconds = 0
phase_index = 0
minutes_passed = 0

PHASES = [
    (">>>>>>>>>>>>>>>>>>>) Inhale (<<<<<<<<<<<<<<<<<<<", 8),
    ("====================| Hold |====================", 8),
    ("<<<<<<<<<<<<<<<<<<<( Exhale )>>>>>>>>>>>>>>>>>>>", 8),
    ("====================| Hold |====================", 8),
]

try:
    while True:
        phase_message, phase_duration = PHASES[phase_index]

        for i in range(phase_duration, 0, -1):
            clear_screen()
            print(f"\n{phase_message}")
            print("                    ", i)
            if total_seconds > 0 and total_seconds % 180 == 0:
                minutes_passed += 3
                print("##################### ", minutes_passed, "minutes finished! #####################")

            time.sleep(1)
            total_seconds += 1

        phase_index = (phase_index + 1) % len(PHASES)
except KeyboardInterrupt:
    print("\n\nExiting Breath Timer. Goodbye!")
