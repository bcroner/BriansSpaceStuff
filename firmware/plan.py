# Shuffles the runs and proves the order was not changed afterwards.
try:
    from binascii import hexlify
    from hashlib import sha256
except ImportError:
    from ubinascii import hexlify
    from uhashlib import sha256


def shuffled(each, rand_bytes):
    """Fair shuffle of `each` runs of every kind. rand_bytes(n) must return n random bytes."""
    runs = ["up"]*each+["down"]*each+["standing"]*each
    for i in range(len(runs)-1, 0, -1):
        limit = 65536-65536 % (i+1)
        while True:
            b = rand_bytes(2)
            x = b[0]*256+b[1]
            if x < limit:
                break
        j = x % (i+1)
        runs[i], runs[j] = runs[j], runs[i]
    return runs


def seal(runs, salt):
    """Fingerprint of the hidden order. Publish it before the test, check it after."""
    return hexlify(sha256((salt+":"+",".join(runs)).encode()).digest()).decode()
