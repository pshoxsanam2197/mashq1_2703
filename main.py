# 1-m
tekshir = lambda x: x if x > 0 else 0
print(tekshir(4))
print(tekshir(-4))

# 2-m
juft = lambda x: x % 2 == 0

print(juft(4))
print(juft(7))

# 3-m
katta = lambda a, b: a if a > b else b

print(katta(5, 9))

# 4-m
holat = lambda x: "Musbat" if x > 0 else "Manfiy"

print(holat(10))
print(holat(-3))

# 5-m
f1 = lambda x: x * 2 if x > 10 else x

print(f1(12))
print(f1(8)) 

# 6-m
son = lambda x: x / 2 if x % 2 == 0 else x * 3

print(son(4)) 
print(son(5))  

# 7-m
s = lambda a, b: a if a < b else b

print(s(7, 3))  

# 8-m
ok = lambda x: "OK" if x % 5 == 0 else "NO"

print(ok(10))  
print(ok(7))   

# 9-m
son= lambda x: 100 if x > 100 else x

print(son(150))  
print(son(80))  

# 10-m
son = lambda x: -x if x < 0 else x

print(son(-9))  
print(son(5))   
