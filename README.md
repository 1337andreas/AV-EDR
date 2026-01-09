# AV-EDR
AV-EDR 3000 is a Python script for Windows that tests your antivirus using a test signature from EICAR.

It works by creating a text file containing said signature, gives your antivirus some time to detect it and then checks if the file still exists.

If the script can still read the file, it means your AV or EDR has not detected it. If it cannot be read, the test is successful as your antivirus either deleted or quarantined the file.

Although the test signature is well-known and harmless, I take no responsibility for any damage done to your system. I have tested it in a controlled environment and provided screenshots of the output in both cases as an example. More information can be found within the script.


HOW TO USE:

-Make sure you don't have AV-TEST.txt

-Run the script

-The script will write to the file and then check if it can read the file.

-Console will tell you whether your antivirus/EDR is working or not.


1337andreas
