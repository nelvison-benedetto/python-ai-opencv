import cv2
import numpy

# Variabili globali per il disegno
drawing = False
ix, iy = -1, -1  #-1 because still not set, are the coordinates

def draw_circle(event, x, y, flags, param):  #params get all from mouse not to code
    global ix, iy, drawing
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(img, (x, y), 100, (0, 255, 0), -1)  # Cerchio verde per il click sinistro
    elif event == cv2.EVENT_RBUTTONDOWN:
        cv2.circle(img, (x, y), 100, (255, 0, 0), -1)  # Cerchio blu per il click destro

def draw_rectangle(event, x, y, flags, param):
    global ix, iy, drawing
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y
    elif event == cv2.EVENT_MOUSEMOVE:  #quando si sposta il mouse draw from (ix,iy) to (x,y)
        if drawing:
            img[:] = 0  # Pulisce l'immagine
            cv2.rectangle(img, (ix, iy), (x, y), (0, 255, 0), -1)  # Disegna il rettangolo in verde
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        cv2.rectangle(img, (ix, iy), (x, y), (0, 255, 0), -1)  # Disegna il rettangolo in verde

# Crea una finestra
cv2.namedWindow("my_drawing")
cv2.setMouseCallback("my_drawing", draw_rectangle)  # Imposta la funzione di callback per il rettangolo

# Crea un'immagine nera
img = numpy.zeros((512, 512, 3), numpy.uint8)

while True:
    cv2.imshow("my_drawing", img)  # Mostra l'immagine nella finestra
    if cv2.waitKey(20) & 0xFF == 27:  # Esc per uscire
        break

cv2.destroyAllWindows()
