import cv2

img = cv2.imread("wildrob.jpg")

while True:
    cv2.imshow(img)
    if cv2.waitKey(1) & 0xFF == 27:  #27 is the ascii number for exit
        break;
        
cv2.destroyAllWindows()