emotion={
"Happy":"😁",
"sad":"😢",
"pitty":"😏",
"shy":"😋",
"angry":"😡"
}
while True:
    print("How do you feel now?")
    choice = input()

    if choice in emotion:
        print( emotion[choice])
    else:
        print("Emotion not recognized. Try again.")

