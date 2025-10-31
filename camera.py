# Python code for Multiple Color Detection 


import numpy as np 
import cv2 


# Capturing video through webcam 
webcam = cv2.VideoCapture(0) 

# Start a while loop 
while(1): 
	
	# Reading the video from the 
	# webcam in image frames 
	_,imageFrame = webcam.read() 

	# Convert the imageFrame in 
	# BGR(RGB color space) to 
	# HSV(hue-saturation-value) 
	# color space 
	hsvFrame = cv2.cvtColor(imageFrame, cv2.COLOR_BGR2HSV) 

	# Set range for red color and 
	# define mask 
	red_lower = np.array([123, 321, 231], np.uint8) 
	red_upper = np.array([180, 255, 255], np.uint8) 
	red_mask = cv2.inRange(hsvFrame, red_lower, red_upper) 

	# Set range for green color and 
	# define mask 
	green_lower = np.array([25, 52, 72], np.uint8) 
	green_upper = np.array([102, 255, 255], np.uint8) 
	green_mask = cv2.inRange(hsvFrame, green_lower, green_upper) 

	# Set range for blue color and 
	# define mask 
	blue_lower = np.array([94, 80, 2], np.uint8) 
	blue_upper = np.array([120, 255, 255], np.uint8) 
	blue_mask = cv2.inRange(hsvFrame, blue_lower, blue_upper)

	purple_lower = np.array([110, 50, 50], np.uint8)
	purple_upper = np.array([140, 255, 255], np.uint8)
	purple_mask = cv2.inRange(hsvFrame, purple_lower, purple_upper)

	white_lower = np.array([0, 0, 200], np.uint8)
	white_upper = np.array([180, 25, 255], np.uint8)
	white_mask = cv2.inRange(hsvFrame, white_lower, white_upper)
	
	black_lower = np.array([0, 0, 0], np.uint8)
	black_upper = np.array([100, 100, 100], np.uint8)
	black_mask = cv2.inRange(hsvFrame, black_lower, black_upper)

	yellow_lower = np.array([20, 100, 100], np.uint8)
	yellowe_upper = np.array([50, 255, 255], np.uint8)
	yellow_mask = cv2.inRange(hsvFrame, yellow_lower, yellowe_upper)

	brown_lower = np.array([10, 60, 20], np.uint8)
	brown_upper = np.array([30, 255, 200], np.uint8)
	brown_mask = cv2.inRange(hsvFrame, brown_lower, brown_upper)

	pink_lower = np.array([140, 100, 100], np.uint8)
	pink_upper = np.array([180, 255, 255], np.uint8)
	pink_mask = cv2.inRange(hsvFrame, pink_lower, pink_upper)

	pink_lower = np.array([140, 100, 100], np.uint8)
	pink_upper = np.array([180, 255, 255], np.uint8)
	pink_mask = cv2.inRange(hsvFrame, pink_lower, pink_upper)
	# Morphological Transform, Dilation 
	# for each color and bitwise_and operator 
	# between imageFrame and mask determines 
	# to detect only that particular color 
	kernel = np.ones((50, 50), "uint8") 
	
	# For red color 
	red_mask = cv2.dilate(red_mask, kernel) 
	res_red = cv2.bitwise_and(imageFrame, imageFrame, 
							mask = red_mask) 
	
	# For green color 
	green_mask = cv2.dilate(green_mask, kernel) 
	res_green = cv2.bitwise_and(imageFrame, imageFrame, 
								mask = green_mask) 
	
	# For blue color 
	blue_mask = cv2.dilate(blue_mask, kernel) 
	res_blue = cv2.bitwise_and(imageFrame, imageFrame, 
							mask = blue_mask)
	
	purple_mask = cv2.dilate(purple_mask, kernel)
	res_purple = cv2.bitwise_and(imageFrame, imageFrame, mask=purple_mask)

	white_mask = cv2.dilate(white_mask, kernel)
	res_white = cv2.bitwise_and(imageFrame, imageFrame, mask=white_mask)

	black_mask = cv2.dilate(black_mask, kernel)
	res_black = cv2.bitwise_and(imageFrame, imageFrame, mask=black_mask)
	
	yellow_mask = cv2.dilate(yellow_mask, kernel)
	res_yellowe = cv2.bitwise_and(imageFrame, imageFrame, mask=yellow_mask)

	brown_mask = cv2.dilate(brown_mask, kernel)
	res_brown = cv2.bitwise_and(imageFrame, imageFrame, mask=brown_mask)
	
	pink_mask = cv2.dilate(pink_mask, kernel)
	res_pink = cv2.bitwise_and(imageFrame, imageFrame, mask=pink_mask)
	# Creating contour to track red color 
	contours, hierarchy = cv2.findContours(red_mask, 
										cv2.RETR_TREE, 
										cv2.CHAIN_APPROX_SIMPLE) 
	
	for pic, contour in enumerate(contours): 
		area = cv2.contourArea(contour) 
		if(area > 300): 
			x, y, w, h = cv2.boundingRect(contour) 
			imageFrame = cv2.rectangle(imageFrame, (x, y), 
									(x + w, y + h), 
									(0, 0, 255), 8) 
			
			cv2.putText(imageFrame, "Red Colour", (x, y), 
						cv2.FONT_HERSHEY_SIMPLEX, 1.0, 
						(0, 0, 255))	 

	# Creating contour to track green color 
	contours, hierarchy = cv2.findContours(green_mask, 
										cv2.RETR_TREE, 
										cv2.CHAIN_APPROX_SIMPLE) 
	
	for pic, contour in enumerate(contours): 
		area = cv2.contourArea(contour) 
		if(area > 4000): 
			x, y, w, h = cv2.boundingRect(contour) 
			imageFrame = cv2.rectangle(imageFrame, (x, y), 
									(x + w, y + h), 
									(0, 255, 0), 2) 
			
			cv2.putText(imageFrame, "Green Colour", (x, y), 
						cv2.FONT_HERSHEY_SIMPLEX, 
						1.0, (0, 255, 0)) 

	# Creating contour to track blue color 
	contours, hierarchy = cv2.findContours(blue_mask, 
										cv2.RETR_TREE, 
										cv2.CHAIN_APPROX_SIMPLE) 
	for pic, contour in enumerate(contours): 
		area = cv2.contourArea(contour) 
		if(area > 300): 
			x, y, w, h = cv2.boundingRect(contour) 
			imageFrame = cv2.rectangle(imageFrame, (x, y), 
									(x + w, y + h), 
									(255, 0, 0), 2) 
			
			cv2.putText(imageFrame, "Blue Colour", (x, y), 
						cv2.FONT_HERSHEY_SIMPLEX, 
						1.0, (255, 0, 0)) 

	contours, hierarchy = cv2.findContours(purple_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
	for pic, contour in enumerate(contours):
		area = cv2.contourArea(contour)
		if area > 300:
			x, y, w, h = cv2.boundingRect(contour)
			imageFrame = cv2.rectangle(imageFrame, (x, y), (x + w, y + h), (128, 0, 128), 2)
			cv2.putText(imageFrame,"Purple Color",(x, y),cv2.FONT_HERSHEY_SIMPLEX,1.0,(128, 0, 128),)

	contours, hierarchy = cv2.findContours(white_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
	for pic, contour in enumerate(contours):
		area = cv2.contourArea(contour)
		if area > 300:
			x, y, w, h = cv2.boundingRect(contour)
			imageFrame = cv2.rectangle(imageFrame, (x, y), (x + w, y + h), (255, 255, 255), 2)
			cv2.putText(imageFrame,"White Color",(x, y),cv2.FONT_HERSHEY_SIMPLEX,1.0,(255, 255, 255),)

	contours, hierarchy = cv2.findContours(black_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
	for pic, contour in enumerate(contours):
		area = cv2.contourArea(contour)
		if area > 300:
			x, y, w, h = cv2.boundingRect(contour)
			imageFrame = cv2.rectangle(imageFrame, (x, y), (x + w, y + h), (0, 0, 0), 2)
	cv2.putText(imageFrame, "Black Color",(x, y),cv2.FONT_HERSHEY_SIMPLEX,1.0,(0, 0, 0),)

	contours, hierarchy = cv2.findContours(yellow_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
	for pic, contour in enumerate(contours):
		area = cv2.contourArea(contour)
		if area > 300:
			x, y, w, h = cv2.boundingRect(contour)
			imageFrame = cv2.rectangle(imageFrame, (x, y), (x + w, y + h), (0, 255, 255), 2)
	cv2.putText(imageFrame,"Yellow Color",(x, y),cv2.FONT_HERSHEY_SIMPLEX,1.0,(0, 255, 255),)

	contours, hierarchy = cv2.findContours(brown_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
	for pic, contour in enumerate(contours):
		area = cv2.contourArea(contour)
		if area > 300:
			x, y, w, h = cv2.boundingRect(contour)
			imageFrame = cv2.rectangle(imageFrame, (x, y), (x + w, y + h), (42, 42, 165), 2)
		cv2.putText(imageFrame,"Brown Color",(x, y),cv2.FONT_HERSHEY_SIMPLEX,1.0,(42, 42, 165),)

	contours, hierarchy = cv2.findContours(pink_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
	for pic, contour in enumerate(contours):
		area = cv2.contourArea(contour)
		if area > 300:
			x, y, w, h = cv2.boundingRect(contour)
			imageFrame = cv2.rectangle(imageFrame, (x, y), (x + w, y + h), (203, 192, 255), 2)
			cv2.putText(imageFrame,"Pink Color",(x, y),cv2.FONT_HERSHEY_SIMPLEX,1.0,(203, 192, 255),)
	# Program Termination 
	cv2.imshow("Multiple Color Detection in Real-TIme", imageFrame) 
	if cv2.waitKey(10) & 0xFF == 27: 
		cap.release() 
		cv2.destroyAllWindows() 
		break
