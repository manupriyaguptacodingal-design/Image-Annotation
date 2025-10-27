import os
import sys
import cv2
import matplotlib.pyplot as plt


def annotate_image(image_path: str):
	"""Load an image, draw two annotated regions, centers, connecting line, and a height arrow.

	Returns the annotated RGB image (numpy array).
	"""
	if not os.path.isfile(image_path):
		raise FileNotFoundError(f"Image not found: {image_path}")

	image = cv2.imread(image_path)
	if image is None:
		raise ValueError(f"Failed to read image: {image_path}")

	# Convert BGR to RGB for correct color display with matplotlib
	image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

	# Get image dimensions
	height, width = image_rgb.shape[:2]

	# Parameters
	pad = 20

	# Step 2: Draw Two Rectangles Around Interesting Regions
	# Rectangle 1: Top-left corner
	rect1_width, rect1_height = 150, 150
	top_left1 = (pad, pad)
	bottom_right1 = (top_left1[0] + rect1_width, top_left1[1] + rect1_height)
	cv2.rectangle(image_rgb, top_left1, bottom_right1, (0, 255, 255), 3)  # Yellow rectangle

	# Rectangle 2: Bottom-right corner
	rect2_width, rect2_height = 200, 150
	top_left2 = (width - rect2_width - pad, height - rect2_height - pad)
	bottom_right2 = (top_left2[0] + rect2_width, top_left2[1] + rect2_height)
	cv2.rectangle(image_rgb, top_left2, bottom_right2, (255, 0, 255), 3)  # Magenta rectangle

	# Step 3: Draw Circles at the Centers of Both Rectangles
	center1_x = top_left1[0] + rect1_width // 2
	center1_y = top_left1[1] + rect1_height // 2
	center2_x = top_left2[0] + rect2_width // 2
	center2_y = top_left2[1] + rect2_height // 2

	cv2.circle(image_rgb, (center1_x, center1_y), 15, (0, 255, 0), -1)  # Filled green circle
	cv2.circle(image_rgb, (center2_x, center2_y), 15, (0, 0, 255), -1)  # Filled red circle

	# Step 4: Draw Connecting Lines Between Centers of Rectangles
	cv2.line(image_rgb, (center1_x, center1_y), (center2_x, center2_y), (0, 255, 0), 3)

	# Step 5: Add Text Labels for Regions and Centers
	font = cv2.FONT_HERSHEY_SIMPLEX
	# Labels above rectangles
	cv2.putText(image_rgb, 'Region 1', (top_left1[0], max(0, top_left1[1] - 10)), font, 0.7, (0, 255, 255), 2, cv2.LINE_AA)
	cv2.putText(image_rgb, 'Region 2', (top_left2[0], max(0, top_left2[1] - 10)), font, 0.7, (255, 0, 255), 2, cv2.LINE_AA)

	# Center labels with offsets
	label_offset_x = 40
	label_offset_y = 40
	cv2.putText(image_rgb, 'Center 1', (center1_x - label_offset_x, center1_y + label_offset_y), font, 0.6, (0, 255, 0), 2, cv2.LINE_AA)
	cv2.putText(image_rgb, 'Center 2', (center2_x - label_offset_x, center2_y + label_offset_y), font, 0.6, (0, 0, 255), 2, cv2.LINE_AA)

	# Step 6: Add Bi-Directional Arrow Representing Height
	arrow_x = width - 50
	arrow_start = (arrow_x, 20)  # Start near the top-right
	arrow_end = (arrow_x, height - 20)  # End near the bottom-right

	# Draw arrows in both directions
	cv2.arrowedLine(image_rgb, arrow_start, arrow_end, (255, 255, 0), 3, tipLength=0.05)
	cv2.arrowedLine(image_rgb, arrow_end, arrow_start, (255, 255, 0), 3, tipLength=0.05)

	# Annotate the height value (place to the left of the arrow)
	height_label_position = (arrow_start[0] - 140, (arrow_start[1] + arrow_end[1]) // 2)
	cv2.putText(image_rgb, f'Height: {height}px', height_label_position, font, 0.8, (255, 255, 0), 2, cv2.LINE_AA)

	return image_rgb


def main():
	# Allow optional command-line override for image path
	image_path = sys.argv[1] if len(sys.argv) > 1 else 'example.jpg'
	try:
		annotated = annotate_image(image_path)
	except Exception as exc:
		print(f'Error: {exc}')
		sys.exit(1)

	# Step 7: Display the Annotated Image
	plt.figure(figsize=(12, 8))
	plt.imshow(annotated)
	plt.title('Annotated Image with Regions, Centers, and Bi-Directional Height Arrow')
	plt.axis('off')
	plt.show()


if __name__ == '__main__':
	main()