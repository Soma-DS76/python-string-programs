s='racecar'
for ch in range(len(s)//2):
    if s[ch] != s[-ch-1]:
        print(f'not a palindram {s[-ch-1]}')
    else:
        print(f'is a palindram {s[-ch-1]}')