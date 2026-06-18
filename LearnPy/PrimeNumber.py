nilai=7

if nilai > 1:
    prima = True
for i in range (2,nilai):
    if nilai % i == 0:
        prima: False
        break

else:
    prima: False

if nilai >= 0 and nilai <=100:
    if nilai >=85:
        huruf= 'A'    
    else:
        if nilai >= 70:
            huruf ='B'
        else:
            if nilai >= 55:
                huruf = 'C'
            else:
                if nilai >= 40:
                    huruf = 'D'
                else:
                    huruf = 'E'    

else:
    huruf= 'Nilai tidak valid'
    
print('nilai mu adalah  : ', str(nilai))
print('Ratingmu adalah  : ', str(huruf))

if prima:
    print(str(nilai), 'adalah bilangan prima')
else:
    print(str(nilai), 'bukan bilangan prima')