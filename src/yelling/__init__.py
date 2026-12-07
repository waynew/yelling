import sys

smallcaps = {
        'a':'ᴀ',
        'b':'ʙ',
        'c': 'ᴄ',
        'd': 'ᴅ',
        'e': 'ᴇ',
        'f': 'ꜰ',
        'g': 'ɢ',
        'h': 'ʜ',
        'i': 'ɪ',
        'j': 'ᴊ',
        'k': 'ᴋ',
        'l': 'ʟ',
        'm': 'ᴍ',
        'n': 'ɴ',
        'o': 'ᴏ',
        'p': 'ᴘ',
        'q': 'ꞯ',
        'r': 'ʀ',
        's': 'ꜱ',
        't': 'ᴛ',
        'u': 'ᴜ',
        'v': 'ᴠ',
        'w': 'ᴡ',
        'x': 'x',
        'y': 'ʏ',
        'z': 'ᴢ',
} 

yelling = str.maketrans(smallcaps)


# ᴛʜᴇ qᴜɪᴄᴋ ʙʀᴏᴡɴ ꜰᴏx ᴊᴜᴍᴘꜱ ᴏᴠᴇʀ ᴛʜᴇ ʟᴀᴢʏ ᴅᴏɢ
def main() -> None:
    if not sys.stdin.isatty():
        text = sys.stdin.read().lower()
    elif len(sys.argv) < 2:
        text = input("ʏᴇʟʟ ꜱᴏᴍᴇᴛʜɪɴɢ: ").lower() or "Hello from yelling!"
    else:
        text = ' '.join(sys.argv[1:]).lower()
    print(text.translate(yelling), end='')
