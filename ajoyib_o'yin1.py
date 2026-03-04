import random

son = random.randint(1,10)
def o_s_topish(x=10):
    """Dastur o'ylagan soni topish oyini uchun funksiya"""
    qadam = 1
    while True:
        k_son = int(input("Men o'ylagan soni kiritng\n>>"))
        if son == k_son:
            print(f"Tabriklayman o'ylangan soni {qadam} urinishda topdingiz")
            break
        elif son > k_son:
            print(f"O'ylangan son {k_son} dan  katta")
        else:
            print(f"oylangan son {k_son} dan kichik")
        qadam += 1
    return qadam


def soni_topish(x=10):
    """Bir soni o'ylaysiz va uni dastur aniqlaydigan funksiya"""
    qadam1 = 1
    dastur_soni = random.randint(1,x)
    while True:
        tekshirish = input(f"Siz o'ylagan son {dastur_soni} mi .Ros bo'lsa (T) bu sondan katta bolsa (+) kichik bo'lsa (-) bosing \n>>")
        if tekshirish == 'T':
            print(f"{qadam1}-qadamda topdim")
            break
        elif tekshirish == '+':
            dastur_soni = random.randint(dastur_soni+1,x)
        else:
            dastur_soni = random.randint(1,dastur_soni-1)
        qadam1 +=1
    return qadam1


def play(x=10):
    yana =True
    while yana:
        print("1-oyin")
        qadam_pc = o_s_topish(x)
        input("2-oyin. Bir son o'ylab holagan tugmangizni bosing")
        qadam1_user = soni_topish(x)
        if qadam_pc > qadam1_user:
            print("Yutim😀")
        elif qadam1_user > qadam_pc:
            print("Tabriklayman siz yutingiz")
        else:
            print("Durang boldi")
        yana = int(input("Yana o'ynaymizmi ha bo'lsa(1) yo'q bo'lsa(0) kiriting \n>>>"))


print("Assalomu alaykum brodar keling bir o'yin oynaymiz son topish")
input("Boshlaymizmi unda (boshlamoqchi bolsangiz hohlagan tugmangizni bosing👌)")

print(play())


        
   




