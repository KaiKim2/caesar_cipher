s = "abcdefghijklmnopqrstuvwxyz"
mess = input("Enter the word: ")
m = int(input("Enter max shift: "))

for n in range(1, m + 1):
    print(f"\nROT{n}: ", end="")

    for i in mess:
        if i in s:
            b = s.index(i)
            a = (b + n) % 26
            print(s[a], end="")
        else:
            print(i, end="")
