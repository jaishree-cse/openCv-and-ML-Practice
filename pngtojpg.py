import cv2
img=cv2.imread(r"C:\Users\ASUS\Downloads\picture.jpeg") #read an image
cv2.imshow('Show' , img)  #display the image
cv2.imwrite(r"C:\Users\ASUS\Downloads\flower.jpg",img) # to save the image

cv2.waitKey(10000)
cv2.destroyAllWindows()


