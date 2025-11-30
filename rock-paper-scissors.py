import random

def menu():
    while True:
        print("\n=== ROCK PAPER SCISSORS ===")

        print("\nAturan:")
        print("- Best of 3 (First to win 2 rounds = Champion!)")
        print("- R = Rock (Batu)")
        print("- P = Paper (Kertas)")
        print("- S = Scissors (Gunting)")

        print("\nRock beats Scissors")
        print("Scissors beats Paper")
        print("Paper beats Rock")

        print("1. Main")
        print("2. Keluar")
        opsi = int(input(">> "))

        if opsi == 1:
            main()
        elif opsi == 2:
            print("\nTerimakasih")
            break
        else:
            print("\nInvalid input!")

def komputer():
    pilihan = ["Rock", "Paper", "Scissors"]
    hasil = random.choice(pilihan)
    return hasil

def main():
    skor_user = 0
    skor_komp = 0
    tebakan = 1
    
    while tebakan < 4:
        hasil = komputer()
        print("\n===========================================")
        print(f"ROUND {tebakan}")
        print("==========================================")
        print(f"Score - Anda: {skor_user} | Komputer: {skor_komp}")
        pilihan = input("\nPilih [R/P/S]: ").lower()

        if pilihan == "r":
            ans = "Rock"
        elif pilihan =="p":
            ans = "Paper"
        elif pilihan == "s":
            ans = "Scissors"
        else:
            print("\nERROR! Input harus R, P, atau S!")
            continue

        print(f"\nAnda memilih : {ans}")
        print(f"Komputer memilih : {hasil.title()}")

        if (hasil == "Scissors" and pilihan == "r") or (hasil == "Paper" and pilihan == "s") or (hasil == "Rock" and pilihan == "p"):
            print("\n🎉 ANDA MENANG ROUND INI!")
            skor_user += 1
            tebakan += 1
        
        elif (hasil == "Paper" and pilihan == "r") or (hasil == "Scissors" and pilihan == "p") or (hasil == "Rock" and pilihan == "s"):
            print("\n💀 KOMPUTER MENANG ROUND INI!")
            skor_komp += 1
            tebakan += 1
        
        else:
            print("\nDRAW! Main lagi!")
            
    else:
        print("\n==========================================")
        print("🏆 GAME OVER 🏆")
        print("==========================================")

        print("\nFinal Score:")
        print(f"Anda: {skor_user} | Komputer: {skor_komp}")

        if skor_komp == skor_user:
            print("\nIMBANG! Coba lagi!")
        elif skor_komp > skor_user:
            print("\n😢 KOMPUTER MENANG! Coba lagi!")
        else:
            print("\n🎊 SELAMAT! ANDA JUARA! 🎊")

if __name__=="__main__":
    menu()