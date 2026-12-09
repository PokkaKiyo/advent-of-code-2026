import sys


def extend_seed(seed: str, target_length: int) -> str:
    s = list(seed)
    for i in range(target_length):
        if len(s) >= target_length:
            break
        segment = s[i : i + i + 1]
        assert len(segment) == i + 1
        s.extend(reversed(segment))

    return "".join(s)


def main() -> int:
    # seed = "abcde"
    # password_start = 60
    # password_length = 8
    seed = "ntrhmspb"
    password_start = 1383
    password_length = 16
    min_length = password_start + password_length
    cryptogram = extend_seed(seed, min_length)
    password = cryptogram[password_start - 1 : password_start - 1 + password_length]
    print(password)

    return 0


if __name__ == "__main__":
    sys.exit(main())
