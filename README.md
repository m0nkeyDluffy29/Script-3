# Script-3

This project appears to be related to chest X-ray image classification, possibly for detecting pneumonia. The folder structure includes datasets for training, validation, and testing, organized into NORMAL and PNEUMONIA categories.

## Project Structure

- `Script.py`: Main script file (details below)
- `archive/`: Contains the chest X-ray datasets, organized as follows:
  - `chest_xray/`: Main dataset directory
    - `train/`, `val/`, `test/`: Each contains `NORMAL/` and `PNEUMONIA/` subfolders with images
- `cropped_photos/`: (Purpose not specified, likely for processed images)

## Usage

1. Place your chest X-ray dataset in the `archive/chest_xray/` directory, maintaining the folder structure.
2. Run the main script:
   ```bash
   python Script.py
   ```
   (Add any required arguments or options here if needed.)

## Requirements

- Python 3.x
- os (standard library)
- pathlib (standard library)
- PIL (Pillow, external library; used as from PIL import Image)

## Dataset

The dataset is organized as follows:

```
archive/chest_xray/
  train/
    NORMAL/
    PNEUMONIA/
  val/
    NORMAL/
    PNEUMONIA/
  test/
    NORMAL/
    PNEUMONIA/
```

## Notes

- The `__MACOSX/` folders are system-generated and can be ignored.
- Update this README with more details about the script's functionality, dependencies, and usage as needed.


