print("kofigurátor zdícího systému")
print("****************************")
print()
uzivatelske_jmeno = input("Zadej uživatelské jméno: ")
heslo = input("Zadej heslo: ")
if uzivatelske_jmeno == "stavebnik" and heslo == "stavba":
    print()
    delka_steny = float(input("zadejte délku stěny (metry): "))
    vyska_steny = float(input("zadejte výšku stěny (metry): "))
    vyska_okna = float(input("zadejte výšku stěny (metry): "))
    sirka_okna = float(input("zadejte šířku stěny (metry): "))
    plocha_steny_s_oknem = delka_steny*vyska_steny
    plocha_okna = vyska_okna*sirka_okna
    plocha_steny_bez_okna = plocha_steny_s_oknem-plocha_okna
    pocet_tvarnic =plocha_steny_bez_okna*10
    print()
    print(f"plocha stěny včetně okna: {plocha_steny_s_oknem} m^2")
    print(f"plocha okna: {plocha_okna} m^2")
    print(f"plocha stěny: {plocha_steny_bez_okna} m^2")
    print(f"Počet tvánic potřebných k vyzdění plochy: {pocet_tvarnic}ks")
    print()
    print("Dostupnost materiálu na pobočkách v ČR")
    print("*" * 38)
 
    print(f"| {'Město':10} | {'Druh materiálu':15} | {'Počet kusů na pobočce':12} |")
 
    print("*" * 56)
 
    print(f"| {'Praha':10} | {'tvárnice':15} | {'500':21} |")
    print(f"| {'Brno':10} | {'tvárnice':15} | {'300':21} |")
    print(f"| {'Ostrava':10} | {'tvárnice':15} | {'700':21} |")
 