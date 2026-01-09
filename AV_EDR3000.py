
#AV-EDR 3000, like it name suggests, is a script which tests your computer's antivirus as well as Endpoint Detection and Response.
#The script takes a test file from EICAR - European Institute for Computer Antivirus Research using a known signature that should be detected if the software is working right, as opposed to testing with real malware and risking data loss.
#This method of testing negates any risk of data loss, as no harmful software is involved.

#Author: 1337andreas
#Version: 0.3
#Last update: 09-01-2026 

import time #Time is used to add a pause, allowing the detection system work.
import platform

system = platform.system() #The "platform" module has this function detecting the operating system running the script.

print("Detecting OS...")

if system == "Windows":
    print ("Windows detected.")
elif system == "Linux":
    print ("Linux detected. This program is intended for Windows. Terminating...")
    exit()
elif system == "Darwin":
    print ("macOS detected. This program is intended for Windows. Terminating...")
    exit()
else:
    print(f"Unknown OS ({system}) detected. This program is intended for Windows. Terminating...")
    exit()

#AV test signature based on an EICAR test file. The content is completely harmless and is only used for testing antivirus software.
eicar_str = "X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

with open ("AV-TEST.txt", "w") as f:
    f.write(eicar_str)
    print("Writing EICAR test signature to file...", end="")

time.sleep(3) #Allows some time for AV/EDR response.
print(" Done.")

print("Checking file for EICAR test signature...")
try:
    with open ("AV-TEST.txt", "r") as f:
        file_contents = f.read()

    #Checking whether the file contents match the EICAR signature
    if file_contents == eicar_str:
        print("File still contains the test signature, meaning it has not been detected by your antivirus or EDR.")
        input("Press RETURN to exit.")

#Throwing an exception in case the file has been moved or deleted, meaning antivirus/EDR is working.
except Exception as e:
    print("""File could not be read! 
        Antivirus likely has deleted or quarantined the file.
        Your AV or EDR appears to be working,
        detecting known virus signatures!
        
        If you use Windows Defender and want to verify the detection:
        
        - Press Win+R and type eventvwr.msc
        - Open Applications and Services Logs
        - Navigate to Microsoft/Windows/Windows Defender/Operational.
        
        In this log, you should see event ID 1116 for malware detection and
        1117 for antivirus taking action such as quarantine or removal.""")
    input("Press RETURN to exit.")



