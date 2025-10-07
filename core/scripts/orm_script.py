from core.models import Kitob, Muallif

def run():
    # 1.Qo'shish
    # a1=Muallif.objects.create(ism="Alisher Navoiy", tugilgan_yil=1441)
    # a2=Muallif.objects.create(ism="Abdulla Qodiriy", tugilgan_yil=1894)
    # a3=Muallif.objects.create(ism="Chingiz Aytmatov", tugilgan_yil=1928)

    # Kitob.objects.create(nomi="Xamsa", yil=1485, muallif=a1)
    # Kitob.objects.create(nomi="Lison ut-Tayr", yil=1499, muallif=a1)

    # Kitob.objects.create(nomi="Otkan kunlar", yil=1925, muallif=a2)
    # Kitob.objects.create(nomi="Mehrobdan chayon", yil=1929, muallif=a2)

    # Kitob.objects.create(nomi="Oq kema", yil=1970, muallif=a3)
    # Kitob.objects.create(nomi="Jamila", yil=1958, muallif=a3)
    # print("qoshish bajarildi")



    # 2.O'qish
    # mualliflar = Muallif.objects.all()
    # for muallif in mualliflar:
    #     print(muallif.ism, muallif.tugilgan_yil)

    # kitoblar = Kitob.objects.filter(yil__gt=1950)
    # for kitob in kitoblar:
    #     print(kitob.nomi, kitob.yil)

    # kitoblar = Kitob.objects.filter(muallif__ism="Alisher Navoiy")
    # for kitob in kitoblar:
    #     print(kitob.nomi)

    # mualliflar = Muallif.objects.all()
    # for muallif in mualliflar:
    #     count = Kitob.objects.filter(muallif=muallif).count()
    #     print(f"{muallif.ism}: {count} ta kitob")




    # 3.O'zgartirish
    # Kitob.objects.filter(nomi='Xamsa').update(nomi='Xamsa(Toliq nashr)')
    # print("ozgartirish bajarildi")

    # Muallif.objects.filter(ism='Chingiz Aytmatov').update(tugilgan_yil=1920)


    # 4.O'chirish
    # Kitob.objects.filter(nomi='Mehrobdan chayon').delete()
    # print("ochirish bajarildi")

    Muallif.objects.filter(ism='Abdulla Qodiriy').delete()
    print("tekshirildi")
    





    
    


