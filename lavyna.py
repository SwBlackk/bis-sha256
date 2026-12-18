from sha256 import sha256
LOGIN = "SwBlackk"
MASKS = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80]

def count_diff_bits(hex1, hex2):
    b1 = bytes.fromhex(hex1)
    b2 = bytes.fromhex(hex2)
    return sum((x ^ y).bit_count() for x, y in zip(b1, b2))


def main():
    orig_bytes = LOGIN.encode("utf-8")
    orig_hash = sha256(orig_bytes)

    print(f"Логін: {LOGIN}")
    print(f"Початковий хеш: {orig_hash}\n")

    diffs = []
    for mask in MASKS:
        modified = bytearray(orig_bytes)
        modified[0] ^= mask
        new_hash = sha256(bytes(modified))
        diff = count_diff_bits(orig_hash, new_hash)
        diffs.append(diff)
        print(f"Маска {mask:02x} | {new_hash} | змінено бітів: {diff}")

    avg = sum(diffs) / len(diffs)
    print(f"\nСереднє за 8 спроб: {avg:.2f} з 256 ({avg / 256 * 100:.2f}%)")

if __name__ == "__main__":
    main()