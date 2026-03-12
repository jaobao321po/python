x= input ("digite um numero:")
y= input ("digite um numero:")
z= input ("digite um numero:")

maior=x
menor=x

if y > maior: 
    maior = y
if z > maior:
     maior = z
        
if y < menor:
    y = menor
if z < menor:
    z = menor    
print("maior:", maior)    