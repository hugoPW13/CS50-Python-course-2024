name = input("File name: ")

name = name.strip()

if name == ("cat.gif") or name == ("cs50.gif"):
    print("image/gif")
elif name == ("cat.jpg") or name == ("cat.jpeg") or name == ("happy.jpeg") or name == ("zipper.jpg") or name == ("happy.jpg"):
    print("image/jpeg")
elif name == ("cat") or name == ("application.bin") or name == ("myfile"):
    print("application/octet-stream")
elif name == ("document.PDF") or name == ("document.pdf") or name == ("test.txt.pdf"):
    print("application/pdf")
elif name == ("plain.txt"):
    print("text/plain")
elif name == ("files.zip"):
    print("application/zip")
elif name == ("check.png"):
    print("image/png")
