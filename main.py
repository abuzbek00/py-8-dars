import sys, datetime as d

O = "yanvar fevral mart aprel may iyun iyul avgust sentyabr oktyabr noyabr dekabr".split()
H = "dushanba seshanba chorshanba payshanba juma shanba yakshanba".split()
K = ("birinchi ikkinchi uchinchi to‘rtinchi beshinchi oltinchi yettinchi sakkizinchi to‘qqizinchi o‘ninchi "
     "o‘n_birinchi o‘n_ikkinchi o‘n_uchinchi o‘n_to‘rtinchi o‘n_beshinchi o‘n_oltinchi o‘n_yettinchi o‘n_sakkizinchi o‘n_to‘qqizinchi yigirmanchi "
     "yigirma_birinchi yigirma_ikkinchi yigirma_uchinchi yigirma_to‘rtinchi yigirma_beshinchi yigirma_oltinchi yigirma_yettinchi yigirma_sakkizinchi yigirma_to‘qqizinchi o‘ttizinchi "
     "o‘ttiz_birinchi").split()

k, o, y = map(int, (sys.argv[1] if len(sys.argv) > 1 else input("Sana (kun.oy.yil): ")).split("."))
s = d.date(y, o, k)
print(f"{s:%d.%m.%Y} — {K[k-1].replace('_', ' ')} {O[o-1]}, {H[s.weekday()]}")