msg = input("Message likho: ").lower()
sender = input("Sender ka naam/number: ")
link = input("Link hai? haan/naahi: ").lower()

score = 0

if "kyc" in msg:
    score = score + 2
if "block" in msg:
    score = score + 2
if "aaj hi" in msg:
    score = score + 1
if "lottery" in msg:
    score = score + 2
if "otp" in msg and "share" in msg:
    score = score + 2

if sender.isdigit():
    score = score + 1

if link == "haan":
    score = score + 1

print("Scam Score:", score)

if score >= 4:
    print("SCAM HAI, Click mat karna")
else:
    print("Safe lag raha hai")
