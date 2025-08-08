import random

# Film məlumatlarını lüğət şəklində saxlayırıq
filmler = {
    "Drama": [
        "The Shawshank Redemption",
        "Forrest Gump",
        "Schindler's List",
        "The Pursuit of Happyness",
        "12 Years a Slave"
    ],
    "Romantik": [
        "The Notebook",
        "Titanic",
        "Pride & Prejudice",
        "La La Land",
        "Before Sunrise"
    ],
    "Qorxu": [
        "The Exorcist",
        "Hereditary",
        "The Conjuring",
        "Get Out",
        "A Quiet Place"
    ],
    "Komediya": [
        "The Hangover",
        "Superbad",
        "Step Brothers",
        "Bridesmaids",
        "Deadpool"
    ],
    "Fantastik": [
        "The Lord of the Rings",
        "Harry Potter (seriya)",
        "Pan's Labyrinth",
        "Stardust",
        "The Chronicles of Narnia"
    ],
    "Bilim kurgu": [
        "Inception",
        "Interstellar",
        "The Matrix",
        "Blade Runner 2049",
        "Arrival"
    ]
}

# Motivasiya sözləri (təkrarlardan təmizlənmiş və səliqəli versiya)
motivasiya_sozleri = [
    "Başarısız insanlar içerisinde bulundukları duruma göre karar verirler. Başarılı insanlar ise olmak istedikleri yere göre karar verirler. - Benjamin Hardy",
    "Sessizce sıkı çalışın, bırakın başarı sesiniz olsun. - Frank Ocean",
    "Hiç kimse başarı merdivenine elleri cebinde tırmanmamıştır. - J. Keth Moorhead",
    "Bir şeyi başarmak ne kadar zorsa, zaferin tadı o kadar güzeldir. - Pelé",
    "Hayat her ne kadar zor görünse de, yapabileceğimiz ve başarabileceğimiz bir şey mutlaka vardır. - Stephen Hawking",
    "Sadece sınırlarını aşmanın riskini alanlar ne kadar ileri gidebildiklerini görürler. - T.S. Elliot",
    "Bir şeye başlayıp başarısız olmaktan daha kötü tek şey hiçbir şeye başlamamaktır. - Seth Godin",
    "Şansa çok inanırım ve ne kadar çok çalıştıysam ona o kadar çok sahip oldum. - Thomas Jefferson",
    "Fırsatlar durup dururken karşınıza çıkmaz, onları siz yaratırsınız. - Chris Grosser",
    "Başarıya çıkan asansör bozuk. Bekleyerek zaman kaybetmeyin, adım adım merdivenleri çıkmaya başlayın. - Joe Girard",
    "Hiçbir şeyden vazgeçme, çünkü sadece kaybedenler vazgeçer. - Abraham Lincoln",
    "Kazanma isteği ve başarıya ulaşma arzusu birleşirse kişisel mükemmelliğin kapısını açar. - Konfüçyüs",
    "Zafer, 'zafer benimdir' diyebilenindir. Başarı ise 'başaracağım' diye başlayarak sonunda 'başardım' diyenindir. - Mustafa Kemal Atatürk",
    "Senin almaya cesaret edemediğin riskleri alanlar, senin yaşamak istediğin hayatı yaşarlar. - Sokrat",
    "Büyük başarılar, büyük riskler almadan elde edilemez. - Herodot",
    "Başarının sırrı, hedefinizi asla gözden kaybetmemektir. - Zig Ziglar",
    "Yapabileceğinize inandığınızda, zaten yolun yarısını geçmişsiniz demektir. - Theodore Roosevelt"
]

def oyun_oyna():
    print("\nAğlımda 1-dən 9-a qədər bir rəqəm tuturam. Tap görüm!")
    tutulan_reqem = random.randint(1, 9)
    try:
        texmin = int(input("Sənin təxminin: "))
        if texmin == tutulan_reqem:
            print("Təbriklər! Tapdın 🎉")
        else:
            print(f"Yox, mən {tutulan_reqem} tutmuşdum.")
    except ValueError:
        print("Zəhmət olmasa yalnız rəqəm daxil et.")

def film_teklif_et():
    print("\nMövcud film növləri:", ", ".join(filmler.keys()))
    film_nov = input("Hansı növ film istəyirsən? ").capitalize()
    
    if film_nov in filmler:
        print("\n" + "\n".join(f"{i+1}. {film}" for i, film in enumerate(filmler[film_nov])))
    else:
        print("Xəta! Düzgün film növü daxil etmədiniz.")

# Əsas proqram
print("Salam, mən ninja botam!")
ad = input("Adın nədir? ")
print(f"Çox şad oldum {ad}!")

while True:
    print("\nNə etmək istəyirsən?")
    print("Seçimlər: Motivasiya, Film önerisi, Oyun, Heçnə, Çıx")
    
    secim = input("Seçiminiz: ").capitalize()

    if secim == "Motivasiya":
        print("\n" + random.choice(motivasiya_sozleri))
    elif secim == "Oyun":
        oyun_oyna()
    elif secim == "Film önerisi":
        film_teklif_et()
    elif secim == "Heçnə":
        print("Yaxşı, istəsən sonra danışarıq 😊")
    elif secim == "Çıx":
        print(f"Görüşərik, {ad}! 👋")
        break
    else:
        print("Xəta! Düzgün seçim etmədiniz.")