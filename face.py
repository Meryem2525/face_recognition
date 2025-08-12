import cv2
import face_recognition
save=cv2.VideoCapture(0)

while True:
    state,kare=save.read()
    if state:
        yuz_konumlari=face_recognition.face_locations(kare)
        
        for  yuz_konumu in yuz_konumlari:
            top,right,bottom,left=yuz_konumu
            cv2.rectangle(kare,(left,top),(right,bottom),(0,255,0),3)
            
            
        
        cv2.imshow("yüz tanıma sistemi",kare)
        
        if cv2.waitKey(1) & 0xff==ord("q"):
            break
        

save.release()
cv2.destroyAllWindows()