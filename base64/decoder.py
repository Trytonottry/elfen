import base64

with open("elfen_base64.txt", "r") as f:
    data = f.read()

with open("ELFEN_Android.zip", "wb") as f:
    f.write(base64.b64decode(data))