
# Color Palette Extractor

A Flask web application that uses the K-Means clustering algorithm to extract the most dominant colors from an uploaded image and display them as a color palette.

## Features
- Upload image via drag-and-drop or file browser
- Instant image preview before color extraction
- Extracts dominant colors using K-Means clustering
- Displays color swatches with corresponding HEX codes
- Clean and responsive user interface

## Tech Stack
- **Backend:** Flask (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Machine Learning:** scikit-learn (K-Means)
- **Image Processing:** Pillow (PIL)
- **Data Handling:** NumPy

## Installation

1. Clone the repository:
   
   git clone https://github.com/yourusername/color-palette-extractor.git
   cd color-palette-extractor

2. Install dependencies:

   pip install -r requirements.txt

3.  Run the application:

   python app.py

4. Open your browser and visit:

   http://127.0.0.1:5000/

5. Requirements
   

   Flask
   numpy
   scikit-learn
   Pillow

##   Project Structure
   ![structure](image.png)

## UI Previwe
     
![input](image-1.png)

## upload image

![upload](image-2.png)

## imagr previwe

![previwe](image-3.png)

## Output

![output](image-4.png)

### How It Works

  User uploads an image (drag-and-drop or file input)

  The image is resized for faster processing

  K-Means clustering is applied to group similar colors

  The top n dominant colors are extracted

  The colors are displayed as swatches with HEX codes

## AUTHOR
    R.DHARANISRI
