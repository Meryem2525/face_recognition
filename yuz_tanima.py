import face_recognition
import cv2
import os
import pickle
import numpy as np

dir_face_name_list = []
dir_face_package_list = []

dir_path = "kaydedilecek_yuz"
for dosya in os.listdir(dir_path):
    if dosya.endswith(".pkl"):
        with open(os.path.join(dir_path, dosya), "rb") as d:
            face_package = pickle.load(d)
            if isinstance(face_package, list) or isinstance(face_package, np.ndarray):
                if len(face_package) > 0:
                    dir_face_package_list.append(face_package[0])
                else:
                    print(f"{dosya} dosyasında encoding yok!")
            else:
                dir_face_package_list.append(face_package)
        dir_face_name_list.append(os.path.splitext(dosya)[0])

print("Kayıtlı İsimler:", dir_face_name_list)
print("Yüz encoding sayısı:", len(dir_face_package_list))

def yuzu_tanimaya_calis():
    save = cv2.VideoCapture(0)
    if not save.isOpened():
        print("Kamera açılamadı!")
        return

    while True:
        ret, frame = save.read()
        if not ret:
            print("Kameradan kare alınamadı!")
            break

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            taninan_yuzun_ismi = "BİLİNMEYEN"

            if dir_face_package_list and face_encoding is not None:
                matches = face_recognition.compare_faces(dir_face_package_list, face_encoding)
                face_distances = face_recognition.face_distance(dir_face_package_list, face_encoding)

                if len(face_distances) > 0:
                    en_yakin_indeks = np.argmin(face_distances)
                    if matches[en_yakin_indeks]:
                        taninan_yuzun_ismi = dir_face_name_list[en_yakin_indeks]

            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 3)
            cv2.putText(frame, taninan_yuzun_ismi, (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 3)

        cv2.imshow("Yüz Tanıma", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Çıkış yapılıyor...")
            break

    save.release()
    cv2.destroyAllWindows()

yuzu_tanimaya_calis()
