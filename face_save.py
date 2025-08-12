import cv2
import face_recognition
import pickle
import tkinter as tk
from tkinter import messagebox, simpledialog
import os

def kaydet():
    isim = simpledialog.askstring("Yüz kaydetme", "Kaydetmek istediğiniz yüzün ismini giriniz")
    if not isim:
        messagebox.showwarning("Uyarı", "Herhangi bir isim girmediniz")
        return

    # Klasör yoksa oluştur
    os.makedirs("kaydedilecek_yuz", exist_ok=True)

    print("Bilgi", "Yüzünüzü kaydetmek için 's' tuşuna basınız.")

    save = cv2.VideoCapture(0)

    while True:
        state, kare = save.read()
        if not state:
            break

        yuz_konumlari = face_recognition.face_locations(kare)

        if yuz_konumlari:
            for (top, right, bottom, left) in yuz_konumlari:
                cv2.rectangle(kare, (left, top), (right, bottom), (0, 255, 0), 3)

        cv2.imshow("Yüz kaydetme", kare)

        if cv2.waitKey(1) & 0xFF == ord("s"):
            if yuz_konumlari:
                kaydedilecek_yuz = face_recognition.face_encodings(kare, yuz_konumlari)
                with open(f"kaydedilecek_yuz/{isim}.pkl", "wb") as dosya:
                    pickle.dump(kaydedilecek_yuz, dosya)
                print("Bilgi", "Yüzünüz başarılı bir şekilde kaydedildi")
            break  # ✅ Döngüden çık

    save.release()
    cv2.destroyAllWindows()

def sil():
    isim=simpledialog.askstring("yuz silme",)
    pass

ana_pencere = tk.Tk()
ana_pencere.title("Yüz kaydetme sistemi")
ana_pencere.geometry("500x300")

tk.Label(ana_pencere, text="Yüzü kaydetmek veya silmek için seçim yapınız").pack(pady=10)
tk.Button(ana_pencere, text="Yeni yüz kaydet", command=kaydet, width=30).pack(pady=10)
tk.Button(ana_pencere, text="Mevcut yüz sil", command=sil, width=30).pack(pady=10)

ana_pencere.mainloop()
