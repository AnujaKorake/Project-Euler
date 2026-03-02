# we need to find the multiples of 3 and 5 upto given n range and later we neeed to add those multiples and return the total sum of that multiples

# my logic :
t = int(input().strip())
for t_itr in range(t):
    n = int(input())
    s = 0
    for i in range(n):
        if i%3 == 0 or i%5 == 0:
            s += 1

    print(s)

# chatgpt optimized solution by using mathematitian formula:

for t_itr in range(t):
    n = int(input())
    s = 0

    m3 = (n-1)//3
    s3 = 3 * m3 * (m3+1) // 2

    m5 = (n-1)//5
    s5 = 5 * m5 * (m5+1) // 2

    m15 = (n-1)//15
    s15 = 15 * m15 * (m15+1) // 2

    result = m3 + m5 - m15
    print(result)

