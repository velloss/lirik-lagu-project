import sys
import time

def jalanin_lirik():
    lirik = [

        ("Kapan terakhir kali kamu dapat tertidur tenang?", 0.1),
        ("~renggang~", 0.1),
        ("Tak perlu memikirkan tentang apa yang akan datang", 0.1),
        ("di esok hari", 0.2),
        ("Tubuh yang berpatah hati bergantung pada gaji", 0.1),
        ("Berlomba jadi asri mengais validasi", 0.1),
        ("Dan aku pun terhadir",0.1),
        ("Seakan paling mahir",0.1),
        ("Menenangkan dirimu",0.1),
        ("Yang merasa terpinggirkan dunia",0.2),
        ("Tak pernah adil",0.1),
        ("Kita semua gagal",0.1),
        ("Angkat minumanmu",0.1),
        ("Bersedih bersama-sama",0.1),
        ("aa aa aa aa aa",0.1),     
        ("Sia-sia",0.1),
        ("Pada akhirnya",0.2),
        ("Putus asa",0.1),
        ("terekam pedih semua", 0.2),
        ("Masalahnya",0.1),
        ("lebih dari yang",0.2),
        ("secukupnya",0.1)
    ]


    delay = [1.7 , 0.3, 0.3, 0.1, 0.1, 0.1, 0.2, 0.5, 0.2, 0.3, 0.2, 0.1, 0.2, 0.5, 0.1, 0.2, 0.1, 0.2, 0.5, 0.1, 0.2, 0.1]
    print("\n==Secukupnya - Hindia ==")
    time.sleep(2)
    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu :
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep( delay_karakter)
        time.sleep(delay[i])
        print('')
    print("!code by V!")

jalanin_lirik()