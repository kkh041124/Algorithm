def main():
    phrases = [
        "give you up", "let you down", "run around and desert you",
        "make you cry", "say goodbye", "tell a lie and hurt you", "stop"
    ]

    t = int(input())
    flag = True

    for _ in range(t):
        s = input()

        if s.startswith("Never gonna "):
            if s not in ["Never gonna " + p for p in phrases]:
                flag = False
                break
        else:
            flag = False
            break

    print("No" if flag else "Yes")

if __name__ == "__main__":
    main()
