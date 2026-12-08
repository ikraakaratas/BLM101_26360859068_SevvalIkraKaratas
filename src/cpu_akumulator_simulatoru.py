
def program_oku(): # Bu kodda amacımız kullanıcıdan komut almak. Bize komut listesini hazırlıyor ve geri veriyor.
    hafiza = []
    while True:
        satir = input("Komut gir (bitirmek için boş bırak): ").upper() # Burada .upper() koymak istedim çünkü küçük harfle girildiğinde program tanınmaz. Onun önüne geçmek istedim.
        if satir == "": # Kullanıcı boş Enter'a basarsa break satırı çalışır ve while döngüsü biter.
            break
        hafiza.append(satir)
    return hafiza


def calistir(hafiza): # Bu kodda amacım ise girilen komutları çalıştırmak.Listeyi alıyor ve Fetch-Decode-Execute yapıyor.
    pc = 0
    acc = 0
    calisiyor = True # Bu kodda bu bir bayrak. Başta çalışıyor çünkü program çalışıyor. HALT komutu gelince False olur ve döngü durur.

    while calisiyor and pc < len(hafiza): # Program çalıştığı ve hafızada komut kaldığı sürece döngü devam eder. Biri bozulursa döngü durur.
        ir = hafiza[pc] # FETCH: PC'nin gösterdiği komutu hafızadan alıp IR'ye koyuyorum        

        # DECODE: komutu işlem (opcode) ve sayı (operand) olarak ayırıyorum.
        parcalar = ir.split() 
        islem = parcalar[0]

        # EXECUTE: işleme göre akümülatörü değiştiriyorum
        if islem == "LOAD":    # Burada acc'nin eski değeri siliniyor ve yerine sayı geliyor.
            acc = int(parcalar[1])
        elif islem == "ADD":   # acc'ye sayıyı ekler.(Toplama yapıyor.)
            acc += int(parcalar[1])
        elif islem == "SUB":   # acc'den sayıyı çıkarır.
            acc -= int(parcalar[1])
        elif islem == "MUL":   # acc'yi sayıyla çarpar.
            acc *= int(parcalar[1])
        elif islem == "HALT":  # Bayrağı False yapar, döngü durur.
            calisiyor = False

        print(f"PC: {pc} | Akümülatör: {acc}")
        pc += 1                # Burada da PC'yi bir artırıyoruz.


program = program_oku()
calistir(program)

