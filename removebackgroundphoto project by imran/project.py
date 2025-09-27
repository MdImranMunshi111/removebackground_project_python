from PIL import Image
from rembg import remove

input_img="#Md Imran Munshi.jpg"

input_img_open=Image.open(input_img)
output_img=remove(input_img_open)
output_img.save("output_img1.png")
print("Process completed.......")