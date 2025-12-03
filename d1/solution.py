import sys

dirs = []
steps = []
with open(sys.argv[1]) as file:
	for line in file:
		if line.strip() == "":
			break
		dir, step = line[0], line[1:]
		dirs.append(dir)
		steps.append(int(step))
dial = 50
ans = 0
for i in range(len(dirs)):
	dir, step = dirs[i], steps[i]
	step_remainder = step % 100
	times = step // 100
	ans += times
	if dir == "L":
		if dial == 0:
			dial = dial - step_remainder + 100
		elif (dial - step_remainder) < 0:
			ans += 1
			dial = dial - step_remainder + 100
		else:
			dial = dial - step_remainder
	elif dir == "R":
		if dial + step_remainder == 100:
			dial = 0
		elif (dial + step_remainder) > 99:
			ans += 1
			dial = dial + step_remainder - 100
		else:
			dial = dial + step_remainder
	if dial == 0:
		ans += 1
print("ANSWER",ans)	
