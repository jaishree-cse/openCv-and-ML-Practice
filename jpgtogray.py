

import cv2
img=cv2.imread(r"C:\Users\ASUS\Downloads\picture.jpeg") #read an image
grayImage=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('original',img)
cv2.imshow('Gray',grayImage)
##if u print now, it prints grayscale and original image

cv2.imwrite(r"C:\Users\ASUS\Downloads\graynew.jpeg",grayImage)

print(img.shape) #prints height,width,number of color pannels
print(img.size)# prints total number of pixels(product of height,width,number of color pannels



