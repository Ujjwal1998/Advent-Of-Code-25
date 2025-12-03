import sys

def check_invalid(s):
    l = 0
    r = 1
    # print(s)
    while r < len(s):
            to_match = s[l:r]
            if s == to_match * (len(s)//len(to_match)):
                return True
            r += 1
        # else:
            # break
    return False
ans = 0
with open(sys.argv[1]) as file:
    for line in file:
        ids = line.strip().split(",")
        for i in ids: 
            start, end = i.split("-")
            for num in range(int(start), int(end) + 1):
                if check_invalid(str(num)):
                    ans += num
print("ANSWER",ans)