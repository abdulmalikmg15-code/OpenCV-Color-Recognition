# OpenCV Color Recognition

## Project Description

This project uses Python and OpenCV to recognize basic colors in images. The program detects red, green, and blue objects and identifies the detected color by displaying its name and drawing a rectangle around the object.

## Technologies Used

* Python
* OpenCV
* NumPy
* Anaconda
* Visual Studio Code

## Project Structure

```text
OpenCV-Color-Recognition/
│
├── main.py
├── requirements.txt
├── image.jpg
├── red.jpg
├── green.jpg
└── blue.jpg
```

## How the Project Works

1. The program reads an image using OpenCV.
2. The image is converted from BGR to HSV color space.
3. Color ranges for red, green, and blue are defined.
4. OpenCV creates a mask to identify the selected colors.
5. The program detects the contours of the colored objects.
6. A rectangle is drawn around the detected object.
7. The detected color name is displayed on the image.

## Installation

Create and activate the Anaconda environment:

```bash
conda create -n opencv_env python=3.10
conda activate opencv_env
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Make sure the images are located in the same folder as `main.py`.

Run the program using:

```bash
python main.py
```

The program will display the red, green, and blue images one by one and identify the detected color.

## Result

The program successfully detects red, green, and blue objects and displays the detected color name with a rectangle around the object.

## Author

Abdulmalik Mohammed Qiqib
