import cv2
import matplotlib.pyplot as plt

# Step 1: Load the Image
image_path="example.jpg"

  # User-provided image path
image=cv2.imread(image_path)  

# Convert BGR to RGB for correct color display with matplotlib
imagergb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)


# Get image dimensions
height , width ,_= imagergb.shape

# Step 2: Draw Two Rectangles Around Interesting Regions
# Rectangle 1: Top-left corner
rect1width,rect1height=150,150

  # Fixed 20 pixels padding from top-left

topleft1=(20,20)

bottom_right1=(topleft1[0]+ rect1width,topleft1[1]+rect1height)

# Yellow rectangle

cv2.rectangle(imagergb,topleft1,bottom_right1,(0,255,255) , 3)


# Rectangle 2: Bottom-right corner
  # 20 pixels padding
  # Magenta rectangle

rect2width,rect2height=200,150
topleft2=(width-rect2width-20, height-rect2height-20)
bottom_right2=(topleft2[0]+ rect2width,topleft2[1]+rect2height)
cv2.rectangle(imagergb,topleft2,bottom_right2,(255,0,255) , 3)

# Step 3: Draw Circles at the Centers of Both Rectangles
center1x=topleft1[0]+rect1width//2
center1y=topleft1[1]+rect1height//2

center2x=topleft2[0]+rect2width//2
center2y=topleft2[1]+rect2height//2


   # Filled green circle

cv2.circle(imagergb , (center1x,center1y) , 15 , (0,255,0) , -1)

    # Filled red circle

cv2.circle(imagergb , (center2x,center2y) , 15 , (0,0,255) , -1)

# Step 4: Draw Connecting Lines Between Centers of Rectangles

cv2.line(imagergb , (center1x,center1y) , (center2x,center2y) , (0,255,0) , 3)

# Step 5: Add Text Labels for Regions and Centers

font=cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(imagergb ,"region1" , (topleft1[0] , topleft1[1]-10) , font , 0.7 , (0,255,255) , 2 , cv2.LINE_AA)
cv2.putText(imagergb ,"region2" , (topleft2[0] , topleft2[1]-10) , font , 0.7 , (255,0,255) , 2 , cv2.LINE_AA)
cv2.putText(imagergb ,"center1" , (center1x-40 , center1y+40) , font , 0.6 , (0,255,0) , 2 , cv2.LINE_AA)
cv2.putText(imagergb ,"center2" , (center2x-40 , center2y+40) , font , 0.6 , (0,0,255) , 2 , cv2.LINE_AA)


# Step 6: Add Bi-Directional Arrow Representing Height
  # Start near the top-right

arrowstart=(width-50 , 20)

  # End near the bottom-right

arrowend=(width-50,height-20)


# Draw arrows in both directions
  # Downward arrow

cv2.arrowedLine(imagergb , arrowstart , arrowend , (255,255,0) , 3 , tipLength=0.05)  

 # Upward arrow

cv2.arrowedLine(imagergb , arrowend , arrowstart , (255,255,0) , 3 , tipLength=0.05)  

# Annotate the height value


# Step 7: Display the Annotated Image

plt.figure(figsize=(12,8))
plt.imshow(imagergb)
plt.show()
