def avto_info(kompaniya,model,rang,korobka,yili,narhi=None):
    """Avtomobil haqidagi ma'lumotlarni lug'at qaytaruvchi funksiya"""
    avto = {
        'kompaniya':kompaniya,
        'model':model,
        'rang':rang,
        'korobka':korobka,
        'yili':yili
        }
    return avto

def avto_kirit():
    """Foydalanuvchiga avto_info funksiyasi yordamida bir nechta avtolar haqidagi ma'lumotlarni bitta ro'yxatga joylash imkonini beruvchi funksiya"""
    avtolar = []
    while True:
        print("QUyidagi ma'lumotlarni kiriting:", end=' ')
        kompaniya = input("Ishlab chiqaruvchi: ")
        model = input("Mashina modeli: ")
        rang = input("Rangi: ")
        korobka = input("Korobka: ")
        yili = input("Ishlab chiqarilgan yili: ")
        narhi = int(input("Narhi: "))
        avtolar.append(avto_info(kompaniya, model, rang, korobka, yili))
        javob = input("Yana avtomobil qo'shasizmi(yes\no)?")
        if javob.lower() == 'no':
            break
    return avtolar
def info_print(avto):
    if avto['narhi']:
     narhi = f" {avto['narhi']}$"
    else:
     narhi = ""
    print(f"{avto['rang'].title()} {avto['kompaniya'].upper()} "
          f"{avto['model'].upper()}, {avto['korobka']} korobka, "
          f"{avto['yili']}-yil, {avto['narhi']}$")
