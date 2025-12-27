import cv2
import numpy as np
#load the image
main_image=cv2.imread('image.png')
if main_image is None:
    print("Image not found")
    exit()#stop the program
#copy the image
copy_image=main_image.copy()
while True:
    #display the original image
    cv2.imshow('Main Image',main_image)
    #wait for a key press
    key=cv2.waitKey(1) & 0xFF
    #c-reset the image
    if key==ord('c'):
        copy_image=main_image.copy()
        #g-convert to grayscale
    elif key==ord('g'):
        copy_image=cv2.cvtColor(copy_image,cv2.COLOR_BGR2GRAY)
    #r- red tint
    elif key==ord('i'):
        copy_image[:,:,0]-0#remove blue
        copy_image[:,:,1]=0#remove green
    #b-blue tint
    elif key==ord('t'):
        copy_image[:,:,1]-0#remove green
        copy_image[:,:,2]=0#remove red
    #g-green tint
    elif key==ord('l'):
        copy_image[:,:,0]-0#remove blue
        copy_image[:,:,2]-0#remove red
    #increase brightness
    elif key==ord('o'):
        copy_image=cv2.add(copy_image,np.array([34]))
    #decrease brightness
    elif key==ord('s'):
        copy_image=cv2.subtract(copy_image,np.array([10]))
    elif key==ord('a'):
        #save the modified image
        cv2.imwrite('filtered_image.png',copy_image)
        print("Image saved as 'filtered_image.png'")
    #exit the loop
    elif key==ord('q'):
        break
    cv2.imshow('Modified Image',copy_image)
cv2.destroyAllWindows()