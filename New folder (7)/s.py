#1
def yigindi(*args)  -> int:
    jami = 0
    for son in args:
        jami=jami+son
    return jami

#2
def eng_katta(*args) -> int:
    tartib=sorted(args,reverse=True)
    return tartib[0]
#3
def soz_qoshadi(*args) -> str:
    return " ".join(args)
#4
def ortacha(*args) -> float:
    jami = 0
    uzun = len(args)
    for son in args:
        jami = jami + son
    return jami / uzun

#5
def xodim(**kwargs) -> str:
    return f"{kwargs}"
#6
def talaba_malumot(**kwargs):
    for i in kwargs.keys():
        return kwargs[i]


#7
def hisob(*args, **kwargs):
    amal = kwargs.get("amal", "yigindi")
    if amal == "yigindi":
        jami = 0
        for son in args:
            jami=jami + son
        return jami
    elif amal == "kopaytma":
        natija = 1
        for son in args:
            natija=natija *son
        return natija



#8
def user_malumot(**kwargs):
    return kwargs

#9
def umumiy_tolov(*narxlar, **kwargs):
    chegirma = kwargs.get("chegirma", 0)  
    jami = 0
    for narx in narxlar:
        jami= jami + narx
    return jami * (1 - chegirma/100)



#10
def salomlashuv(*args, **kwargs):
    salom = kwargs.get("salom")
    for ism in args:
        print(f"{salom}, {ism}!")

salomlashuv("Ali", "Vali", "Laylo", salom="Hello")
