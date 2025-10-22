ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
def encode_base62(num: int) -> str:
    if num == 0:
        return '0'
    out = []
    n = num
    while n > 0:
        out.append(ALPHABET[n % 62])
        n //= 62
    return ''.join(reversed(out))
