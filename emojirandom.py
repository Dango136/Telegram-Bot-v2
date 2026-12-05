import random

def gen_pass(pass_length):
    elements = "😀😁😂🤣😃😄😅😆😉😊😋😎😍😘🥰😗😙😚🙂🤗🤩🤔🤨"
    emoji = ""
    for i in range(pass_length):
        emoji += random.choice(elements)
    print(emoji)
    return emoji