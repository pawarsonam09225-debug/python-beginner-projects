import time
import sys

def print_lyrics():
    lyrics = [
        "🎶Sochu ke milni te bolaanga ki",
        "😍Teri taan gallaach... shaayari",
        "vekhegi mainu te sochugi kya tu🎶",
        "🎊Mitti da banda main, tu taan pari...",
        "ishqe di galiyach, khoya e dil ve",
        "Aas lagaaye ik jaaye tu mil ve🤩",
        "aan de soni❤️",
        "karaan man kitne jatan 0 soni",
        "Dooron dooron main(●'◡'●)"
    ]

    delays = [1.0,1.0,1.0,0.11,0.5,0.5,0.5,0.8,0.09,0.16]

    print("Dooron Dooron :\n")
    time.sleep(1.4)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.1)
        print()
        time.sleep(delays[i])

print_lyrics()        
