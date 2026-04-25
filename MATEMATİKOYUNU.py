# 1-> TOPLAMA 2-> ÇIKARMA 3-> ÇARPMA 4-> FAKTÖRİYEL
import random
import time
import math

skor = 0
while True:
    
    a = random.randint(1,4)
    print("Lütfen bekleyin yeni soru hazırlanıyor...")
    time.sleep(2)

    if a==1:
        print("Toplama işlemi ->")
        ilksayi = random.randint(1,20)
        ikincisayi = random.randint (1,20)
        print("lütfen",ilksayi,"ile",ikincisayi,"sayılarının toplamını giriniz")
        sonuc = int(input("cevap:"))
        
        if (sonuc==ilksayi+ikincisayi):
            print("tebrikler doğru bildiniz")
            skor =skor+1
            print("mevcut skorunuz:",skor)
            time.sleep(2)
        else:
            print("yanlış! doğru cevap:",ilksayi+ikincisayi)
            skor = skor-3
            print("mevcut skorunuz:",skor)
            time.sleep(2)
            
            
    elif a==2:
        print("çıkarma işlem->")
        ilksayi = random.randint(1,20)
        ikincisayi = random.randint(1,20)
        print("lütfen",ilksayi,"-",ikincisayi,"işleminin sonucunu giriniz")
        sonuc = int(input("cevap:"))
        
        if (sonuc== ilksayi-ikincisayi):
            print("tebrikler doğru bildiniz")
            skor =skor+1
            print("mevcut skorunuz:",skor)
            time.sleep(2)
        else:
            print("yanlış doğru cevap:",ilksayi-ikincisayi)
            skor = skor-3
            print("mevcut skorunuz:",skor)
            time.sleep(2)
            
    elif a==3:
        print("çarpma işlemi->")
        ilksayi = random.randint(1,10)
        ikincisayi = random.randint(1,10)
        print("lütfen",ilksayi,"*",ikincisayi,"işleminin sonucunu giriniz")
        sonuc = int(input("cevap:"))
        
        if (sonuc== ilksayi*ikincisayi):
            print("tebrikler doğru bildiniz")
            skor =skor+1
            print("mevcut skorunuz:",skor)
            time.sleep(2)
        else:
            print("yanlış ! doğru cevap:",ilksayi*ikincisayi)
            skor = skor-3
            print("mevcut skorunuz:",skor)
            time.sleep(2)
            
    elif a== 4:
        print("faktöriyel işlemi->")
        ilksayi = random.randint(1,5)
        print("lütfen",ilksayi,"sayısının faktöriyelini hesaplayınız")
        sonuc = int(input("cevap:"))
        
        if (sonuc == math.factorial(ilksayi)):
            print("tebrikler doğru bildiniz")    
            skor =skor+1   
            print("mevcut skorunuz:",skor)
            time.sleep(2) 
        else:
            print("yanlış! doğru cevap:",math.factorial(ilksayi))
            skor = skor-3
            print("mevcut skorunuz:",skor)
            time.sleep(2)