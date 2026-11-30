def caesar(text, k):
    res = ""
    for c in text:
        if c.islower():
            res += chr((ord(c)-ord('a') + k) % 26 + ord('a'))
        elif c.isupper():
            res += chr((ord(c)-ord('A') + k) % 26 + ord('A'))
        else:
            res += c
    return res

msg = input("输入文本：")
key = int(input("密钥："))
enc = caesar(msg, key)
dec = caesar(enc, -key)
print("加密：", enc)
print("解密：", dec)