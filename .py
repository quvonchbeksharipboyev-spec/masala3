 def case1():
    n = int(input("1-7 kiriting: "))
    days = {
        1: "Dushanba", 2: "Seshanba", 3: "Chorshanba",
        4: "Payshanba", 5: "Juma", 6: "Shanba", 7: "Yakshanba"
    }
    print(days.get(n, "Xato"))

def case2():
    k = int(input("1-5 baho kiriting: "))
    grades = {
        1: "yomon", 2: "qoniqarsiz", 3: "qoniqarli",
        4: "yaxshi", 5: "a'lo"
    }
    print(grades.get(k, "xato"))

def case3():
    n = int(input("Oy raqami: "))
    if n in [12, 1, 2]:
        print("qish")
    elif n in [3, 4, 5]:
        print("bahor")
    elif n in [6, 7, 8]:
        print("yoz")
    elif n in [9, 10, 11]:
        print("kuz")
    else:
        print("xato")

def case4():
    m = int(input("Oy raqami: "))
    if m in [1,3,5,7,8,10,12]:
        print(31)
    elif m in [4,6,9,11]:
        print(30)
    elif m == 2:
        print(28)
    else:
        print("xato")

def case5():
    a = float(input("A: "))
    b = float(input("B: "))
    amal = int(input("1:+ 2:- 3:/ 4:* -> "))
    
    if amal == 1:
        print(a + b)
    elif amal == 2:
        print(a - b)
    elif amal == 3:
        if b != 0:
            print(a / b)
        else:
            print("0 ga bo‘lish mumkin emas")
    elif amal == 4:
        print(a * b)
    else:
        print("xato")

def case6():
    birlik = int(input("1-dm,2-km,3-m,4-mm,5-cm: "))
    u = float(input("Uzunlik: "))
    
    if birlik == 1:
        print(u / 10)
    elif birlik == 2:
        print(u * 1000)
    elif birlik == 3:
        print(u)
    elif birlik == 4:
        print(u / 1000)
    elif birlik == 5:
        print(u / 100)
    else:
        print("xato")

def case7():
    birlik = int(input("1-kg,2-mg,3-g,4-t,5-sentner: "))
    o = float(input("Og‘irlik: "))
    
    if birlik == 1:
        print(o)
    elif birlik == 2:
        print(o / 1_000_000)
    elif birlik == 3:
        print(o / 1000)
    elif birlik == 4:
        print(o * 1000)
    elif birlik == 5:
        print(o * 100)
    else:
        print("xato")

def case8():
    D = int(input("Kun: "))
    M = int(input("Oy: "))
    
    days = {1:31,2:28,3:31,4:30,5:31,6:30,
            7:31,8:31,9:30,10:31,11:30,12:31}
    
    if M in days and 1 <= D <= days[M]:
        print(f"{D:02d}.{M:02d}")
    else:
        print("xato")

def case9():
    D = int(input("Kun: "))
    M = int(input("Oy: "))
    
    days = {1:31,2:28,3:31,4:30,5:31,6:30,
            7:31,8:31,9:30,10:31,11:30,12:31}
    
    D += 1
    if D > days[M]:
        D = 1
        M += 1
        if M > 12:
            M = 1
    
    print(f"{D:02d}.{M:02d}")

def case10():
    Y = input("Yo‘nalish (s/j/q/g): ")
    K = int(input("0-oldinga,1-chap,2-o‘ng: "))
    
    dirs = ['s','q','j','g']
    idx = dirs.index(Y)
    
    if K == 1:
        idx = (idx - 1) % 4
    elif K == 2:
        idx = (idx + 1) % 4
    
    print(dirs[idx])

def case11():
    C = input("Boshlang‘ich yo‘nalish (s/j/q/g): ")
    K1 = int(input("1-komanda: "))
    K2 = int(input("2-komanda: "))
    
    dirs = ['s','q','j','g']
    idx = dirs.index(C)
    
    def turn(i, k):
        if k == 0:
            return (i + 1) % 4
        elif k == 1:
            return (i - 1) % 4
        elif k == 2:
            return (i + 2) % 4
        return i
    
    idx = turn(idx, K1)
    idx = turn(idx, K2)
    
    print(dirs[idx])


# ====== MENYU ======
while True:
    print("\n--- MENU ---")
    print("1-Case1  2-Case2  3-Case3  4-Case4")
    print("5-Case5  6-Case6  7-Case7  8-Case8")
    print("9-Case9 10-Case10 11-Case11  0-Chiqish")
    
    tanlov = int(input("Tanlang: "))
    
    if tanlov == 1: case1()
    elif tanlov == 2: case2()
    elif tanlov == 3: case3()
    elif tanlov == 4: case4()
    elif tanlov == 5: case5()
    elif tanlov == 6: case6()
    elif tanlov == 7: case7()
    elif tanlov == 8: case8()
    elif tanlov == 9: case9()
    elif tanlov == 10: case10()
    elif tanlov == 11: case11()
    elif tanlov == 0:
        print("Dastur tugadi")
        break
    else:
        print("Noto‘g‘ri tanlov")