from math import gcd, lcm

MOD = 998244353

def order10(m):
    if gcd(10, m) != 1:
        return None

    r = 1 % m
    cnt = 0

    while True:
        r = r * 10 % m
        cnt += 1

        if r == 1 % m:
            return cnt

def main():
    A, B, K = map(int, input().split())

    p = order10(A)

    if p is None:
        print(-1)
        return

    q = order10(B)

    if q is None:
        n = p * K

    elif p % q == 0:
        print(-1)
        return

    else:
        L = lcm(p, q)

        def count(n):
            return n // p - n // L

        left = 0
        right = 2 * p * K

        while right - left > 1:
            mid = (left + right) // 2

            if count(mid) >= K:
                right = mid
            else:
                left = mid

        n = right

    print((pow(10, n, MOD) - 1) % MOD)

if __name__ == "__main__":
    main()
