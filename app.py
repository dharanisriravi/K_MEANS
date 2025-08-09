from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os
import numpy as np
from sklearn.cluster import KMeans
from PIL import Image
import io
import base64

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

def extract_colors(image_path, num_colors=5):
    img = Image.open(image_path)
    img = img.resize((150, 150))  # speed up processing
    img_np = np.array(img)
    img_np = img_np.reshape((-1, 3))

    kmeans = KMeans(n_clusters=num_colors, random_state=42)
    kmeans.fit(img_np)
    colors = kmeans.cluster_centers_.astype(int)

    hex_colors = ['#%02x%02x%02x' % tuple(color) for color in colors]
    return hex_colors

@app.route("/", methods=["GET", "POST"])
def index():
    colors = []
    uploaded_img = None
    if request.method == "POST":
        if 'image' not in request.files:
            return render_template("index.html", colors=[], error="No file uploaded.")

        file = request.files['image']
        if file.filename == '':
            return render_template("index.html", colors=[], error="No file selected.")

        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        file.save(file_path)

        colors = extract_colors(file_path)

        # Convert image to base64 for inline display
        with open(file_path, "rb") as img_file:
            encoded_img = base64.b64encode(img_file.read()).decode('utf-8')
        uploaded_img = f"data:image/jpeg;base64,{encoded_img}"

    return render_template("index.html", colors=colors, uploaded_img=uploaded_img)

if __name__ == "__main__":
    app.run(debug=True)
