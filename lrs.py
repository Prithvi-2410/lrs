def LRS(a, b):
    n = len(a)
    m = len(b)

    
    c = [[0] * (m + 1) for _ in range(n + 1)]

   
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1] and i != j:
                c[i][j] = 1 + c[i - 1][j - 1]  
            else:
                c[i][j] = max(c[i - 1][j], c[i][j - 1])  

            
    for row in c:
              print(row)
    i, j = n, m
    lrs_seq = []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1] and i != j:
            lrs_seq.append(a[i - 1])
            i -= 1
            j -= 1
        elif c[i - 1][j] > c[i][j - 1]:
            i -= 1
        else:
            j -= 1
    lrs_seq.reverse()

   
    print("Actual LRS:", "".join(lrs_seq))
    print("Length of Actual LRS:", len(lrs_seq))



s1 = "AABEBCDD"
s2 = "AABEBCDD"
LRS(s1, s2)

              
              