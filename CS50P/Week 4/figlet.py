from pyfiglet import Figlet
import random
import sys

figlet = Figlet()

if len(sys.argv) == 1:
    n = True
elif len(sys.argv) == 3 and (sys.argv[1] == "-f" or sys.argv[2] == ("--font")):
    n = False
else:
    print("Error no such file of dictorie")
    sys.exit(1)

if n == False:
    try:
        figlet.setFont(font = sys.argv[2])
    except:
        print("Invalid")
        sys.exit(1)
else:
    font = random.choice(figlet.getFonts())

fi = input("Input: ")

print("Output:")
print(figlet.renderText(fi))
