import sys
import re

def encode(code):
    if not re.fullmatch(r"[0-9]{13}", code):
        raise ValueError("Expected 13 ASCII digits")
    if sum(int(c) * (1 if i % 2 == 0 else 3) for i,c in enumerate(code)) % 10:
        raise ValueError("Invalid EAN-13 check digit")
    left = "0001101 0011001 0010011 0111101 0100011 0110001 0101111 0111011 0110111 0001011".split()
    right = [x.translate(str.maketrans("01","10")) for x in left]
    parity = "LLLLLL LLGLGG LLGGLG LLGGGL LGLLGG LGGLLG LGGGLL LGLGLG LGLGGL LGGLGL".split()[int(code[0])]
    a = "".join(left[int(d)] if p == "L" else right[int(d)][::-1] for d,p in zip(code[1:7], parity))
    return "101" + a + "01010" + "".join(right[int(d)] for d in code[7:]) + "101"

if __name__ == "__main__":
    print(encode(sys.argv[1]))
