import sys

import os

from PIL import Image

#Grab first and second Argument

source_folder = sys.argv[1]

output_folder = sys.argv[2]

#Check if new/ exists, if not create it
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

#Loop through pokedex
for image_name in os.listdir(source_folder):
    img = Image.open(f'{source_folder}{image_name}')
    clean_name = os.path.splitext(image_name)[0]
    #Convert images to png
    #Save them to new folder
    img.save(f'{output_folder}{clean_name}.png', 'png')
    print("All done")


