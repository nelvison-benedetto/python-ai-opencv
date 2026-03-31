import numpy, cv2

drawing = False
ix, iy = -1, -1

def draw_circle(event, x, y, flags, param):
    global ix, iy, drawing
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(img_sized, (x, y), 50, (0, 255, 0), 10)
    elif event == cv2.EVENT_RBUTTONDOWN:
        cv2.circle(img_sized, (x, y), 50, (255, 0, 0), 10)


img = cv2.imread("atlas1.jpg")
img_sized = cv2.resize(img,(0,0),img, 0.6, 0.6 )
#correctimg = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

cv2.namedWindow("Drawing Circles")
cv2.setMouseCallback("Drawing Circles", draw_circle)
while True:
    cv2.imshow("Drawing Circles", img_sized)
    if cv2.waitKey(20) & 0xFF == 27:
        break;

