import os 
from PIL import Image
from pathlib import Path

def batch_crop_folder(input_folder, output_folder, target_width, target_height):
  Path(output_folder).mkdir(parents=True, exist_ok=True)

  valid_extension = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')

  for filename in os.listdir(input_folder):
    if filename.lower().endswith(valid_extension):
      input_path = os.path.join(input_folder, filename)
      output_path = os.path.join(output_folder, f"cropped_{filename}")

      try:
        with Image.open(input_path) as img:
          img_width, img_height = img.size

          upper = img_height - target_height
          if upper < 0:
            upper = 0


          crop_box = (100, 100, target_width, img_height)

          cropped_img = img.crop(crop_box)

          cropped_img.save(output_path)
          print(f"Processed: {filename}: Cropped {target_height}px from the bottom.")
      except Exception as e:
        print(f"Error on {filename}: {e}")

INPUT_DIR = "YOUR_INPUT_FOLDER_NAME"
OUTPUT_DIR = "YOUR_OUTPUT_FOLDER_NAME"
TARGET_WIDTH = 940
TARGET_HEIGHT = 600

batch_crop_folder(INPUT_DIR, OUTPUT_DIR, TARGET_WIDTH, TARGET_HEIGHT)