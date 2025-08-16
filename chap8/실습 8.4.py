instr = "1반:8:10:7:6:5\n2반:4:4:5:10:8:8:8\n3반:6:7:9:10:7:5\n4반:9:10:9:3"

lines = instr.splitlines()
for line in lines:
    sp = line.split(":")
    sum = 0
    for n in range(1, len(sp)):
        sum += int(sp[n])
    print("%s 평균 : %.2f" % (sp[0], sum/(len(sp)-1)))