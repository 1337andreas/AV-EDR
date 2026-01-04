
#AV-EDR 3000, like it name suggests, is a script which tests your computer's antivirus as well as Endpoint Detection and Response.
#The script takes a test file from EICAR - European Institute for Computer Antivirus Research using a known signature that should be detected if the software is working right, as opposed to testing with real malware and risking data loss.
#This method of testing negates any risk of data loss, as no harmful software is involved.

#Btw, this is just a little uni assignment but I still reckoned it'd be worth sharing. 

#Author: 1337andreas
#Last update: 04-01-2026 

import platform
system = platform.system() #The "platform" module has this function detecting the operating system running the script.

print("Detecting OS...")

if system == "Windows":
    print ("Windows detected.")
elif system == "Linux":
    print ("Linux detected. This programme is intended for Windows. Terminating...")
    exit()
elif system == "Darwin":
    print ("macOS detected. This programme is intended for Windows. Terminating...")
    exit()
else:
    print(f"Unknown OS ({system}) detected. This programme is intended for Windows. Terminating...")
    exit()

#AV test signature based on an EICAR test file. The content is completely harmless and is just used for testing antivirus software.
eicar_str = "X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"