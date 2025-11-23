                                                              roman_number_info.py
#!/usr/bin/env python3

import phonenumbers
from phonenumbers import geocoder, carrier, timezone
import os

# Banner
def banner():
    os.system("clear")
    print("\033[1;32m")
    print("██████╗  ██████╗ ███╗   ███╗ ███╗   ██╗███████╗██████╗ ")
    print("██╔══██╗██╔═══██╗████╗ ████║ ████╗  ██║██╔════╝██╔══██╗")
    print("██████╔╝██║   ██║██╔████╔██║ ██╔██╗ ██║█████╗  ██████╔╝")
    print("██╔══██╗██║   ██║██║╚██╔╝██║ ██║╚██╗██║██╔══╝  ██╔══██╗")
    print("██║  ██║╚██████╔╝██║ ╚═╝ ██║ ██║ ╚████║███████╗██║  ██║")
    print("╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝ ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝")
    print(" ")
    print("\033[1;34mROMAN NUMBER INFO – Created By haCker Roman")
    print("Follow: instagram.com/roman_editz16\033[0m")
    print(" ")

# Main Tool
def number_info():
    banner()
    number = input("\033[1;33mEnter Phone Number with Country Code (e.g. +919876543210): \033[0m")

    try:
        parsed = phonenumbers.parse(number)

        print("\n\033[1;36m--- Number Information ---\033[0m")

        # Country / Region
        region = geocoder.description_for_number(parsed, "en")
        print(f"\033[1;32mLocation:\033[0m {region}")

        # Carrier
        sim = carrier.name_for_number(parsed, "en")
        print(f"\033[1;32mCarrier:\033[0m {sim}")

        # Time Zone
        zones = timezone.time_zones_for_number(parsed)
        print(f"\033[1;32mTime Zone:\033[0m {zones}")

        # Valid or not
        valid = phonenumbers.is_valid_number(parsed)
        print(f"\033[1;32mValid Number:\033[0m {valid}")

    except:
        print("\033[1;31mInvalid Number! Please check format.\033[0m")

# Run
number_info()

