resolution=64
buff=[]
for y in range(resolution):
	buff.append([])
	for x in range(resolution):
		buff[y].append(0)

buff[0][1]=1
for y in range(1,resolution):
	for x in range(1,resolution):
		buff[y][x]=buff[y-1][x]+buff[y-1][x-1]
for i in range(resolution):
	for j in range(resolution):
		if buff[i][j]%2==0:
			buff[i][j]=" "
		else:
			buff[i][j]="#"
for i in range(resolution):
	buff[i]="".join(buff[i])
for i in buff:
	print(i)