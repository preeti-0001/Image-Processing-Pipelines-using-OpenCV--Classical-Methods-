# 📌 Image Processing Pipelines using OpenCV (Classical Methods)

This repository contains implementations of **classical image processing pipelines** using **OpenCV and NumPy**, focusing on segmentation, region analysis, histogram equalization, and noise removal.

All implementations are **deterministic, explainable**, and based on **fundamental computer vision techniques**.

---

## 🧪 Problem Statements & Implementations

---

## **Q1. Blob Separation using Region-Based Analysis**

**Input Image:**
<img src="inputs/img1.png" width="300" alt="Input Image 1">

**Objective:**
Separate two distinct types of blobs present in the image using classical segmentation and region-based analysis.

**Techniques Used:**

* Otsu Global Thresholding
* Connected Component Analysis (8-connected)
* Area-Based Blob Filtering

**Notebooks:**

* `blob_separation/thresholding.ipynb`
* `blob_separation/area-based_connected_component_analysis.ipynb`

---

## **Q2. Rice Object Extraction using Thresholding**

**Input Image:**
<img src="inputs/img2.png" width="300" alt="Example Image 2">

**Objective:**
Extract rice grains from the background using intensity-based thresholding methods.

**Techniques Used:**

* Global Thresholding
* Adaptive / Region-Based Thresholding
* Binary Masking and Object Extraction

**Notebooks:**

* `rice_extraction/adaptive_thresholding.ipynb`
* `rice_extraction/multiple_thresholding.ipynb`

---

## **Q3. Histogram Equalization for Contrast Enhancement**

**Input Images:**
* <img src="inputs/img3.png" width="300" alt="Input Image 3">
* <img src="inputs/img4.png" width="300" alt="Input Image 4">

**Objective:**
Enhance contrast in grayscale images using histogram equalization.

**Techniques Used:**

* Global Histogram Equalization
* Intensity Redistribution

**Notebook:**

* `equilization_histogram/histogram_equalization.ipynb`

---

## **Q4. Noise Removal using Morphological Operations**

**Input Images:**

* <img src="inputs/img5.png" width="300" alt="Input Image 5">
* <img src="inputs/img6.png" width="300" alt="Input Image 6">
* <img src="inputs/img7.png" width="300" alt="Input Image 7">
* <img src="inputs/img8.png" width="300" alt="Input Image 8">

**Objective:**
Remove salt-and-pepper noise and small unwanted structures while preserving meaningful objects.

**Techniques Used:**

* Median Filtering
* Morphological Opening
* Connected Component–Based Noise Removal

**Notebooks:**

* `noise_removals/morphological_image_denoising.ipynb`
* `noise_removals/morphological_noise_removal_using_connected_components.ipynb`

---


## **Q4. Add noise to the image**

**Input Images:**

* <img src="inputs/img5.png" width="300" alt="Input Image 5">

**Objective:**
Add different types of 

**Techniques Used:**

* Median Filtering
* Morphological Opening
* Connected Component–Based Noise Removal

**Notebooks:**

* `noise_removals/morphological_image_denoising.ipynb`
* `noise_removals/morphological_noise_removal_using_connected_components.ipynb`

---

## 🧠 Design Philosophy

* Classical and explainable computer vision methods
* No machine learning or deep learning
* Fast, deterministic pipelines
* Suitable for academic, industrial, and embedded vision use cases

---

## 🛠 Requirements

```bash
pip install -r requirements.txt
```

**Libraries**

* OpenCV
* NumPy
* Jupyter Notebook

---

## ▶️ How to Run

1. Navigate to the required module folder
2. Open the notebook:

   ```bash
   jupyter notebook <notebook_name>.ipynb
   ```
3. Input images are read from:

   ```
   img/input/
   ```
4. Outputs are generated inside the same module directory.

---

## 👤 Author

**Preeti Dudi**
M.Tech – Automation & Robotics
Focus Areas: Computer Vision, Robotics, Image Analysis

---

## 📄 License

For academic and educational use.

---
