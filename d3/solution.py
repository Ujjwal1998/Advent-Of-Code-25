import sys


def findMax(s):
    l = 0
    m = ""
    strikes = 88
    while l < len(s):
        if strikes == 0:
            return m + s[l : l + (12 - len(m))]
        local_max = s[l]
        for r in range(l + 1, l + strikes + 1):
            if local_max < s[r]:
                local_max = s[r]
                strikes = strikes - (r - l)
                l = r
        m = m + local_max
        l += 1
        if len(m) == 12:
            return m


ans = 0
with open(sys.argv[1]) as file:
    for line in file:
        ans += int(findMax(line))
print("ANSWER", ans)
