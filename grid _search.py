def grid_search(G,P):
    
    rows_g = len(G)
    rows_p = len(P)
    
    for i in range(rows_g-rows_p +1):
        start = G[i].find(P[0])
        while start != -1:
            found = True
            for j in range(1,rows_p):
                if G[i+j][start:start+len(P[j])] != P[j]:
                    found = False
                    break
            if found:
                return "YES"
            start = G[i].find(P[0], start +1)
    return "NO"
    
    
G = [
'7283455864',
'6731158619',
'8988242643',
'3830589324',
'2229505813',
'5633845374',
'6473530293',
'7053106601'
]
P = [
'9505',
'3845',
'3530'
]

print(grid_search(G,P))