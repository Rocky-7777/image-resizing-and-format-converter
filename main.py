from PIL import Image
images = Image.open("input.jpg")
new_widthOfImage = 500
new_heightOfImage = 500
resized_images = images.resize((new_widthOfImage,new_heightOfImage))
resized_images.save("resized_image.jpg")
resized_images.save("converted_image.png")
resized_images.save("converted_image.bmp")
print("Image is resized and converted to png,bmp successfully!")