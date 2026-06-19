pustaka = '===== BIODATA ====='
nama = 'Lorem Ipsum dolor es tabes'
nim = '1234567890'

#variabel dan operraatorr aritmatika
arit = '===== Aritmatika ====='
x = 20
y = 8
z = x%y

#operator assigment
assis = '===== Assigment ====='
a = 8
a &= 6

#operator komprasi
komprasi = '===== Comprassion ====='
b = 9
c = 10
hasil = b>=10

print (pustaka, 'nama saya adalah = ' + nama, 'nim saya adalah = ' + nim, sep='\n')
print('\n' + arit , 'hasil dari x modulus y : ' + str(z) , '\n' + assis,'hasil dari asigment variabel (a) : ' + str(a), sep='\n')  
print('\n' + komprasi , 'apakah b lebih besar sama dengan 10? : ' + str(hasil), sep='\n') 