AdShield

AdShield is a machine learning–based system designed to detect ad manipulation in Android applications (APK files). It analyzes application data and predicts whether an app contains suspicious or manipulated advertising behavior.

🔍 Overview

Ad manipulation in mobile apps can mislead users, affect revenue systems, and introduce security risks.
AdShield addresses this by combining:

APK analysis
Machine learning models
A web-based interface (Django)

The system allows users to upload APK files and receive predictions about potential ad manipulation.

⚙️ Features
📱 APK Analysis – Upload Android applications for inspection
🤖 ML-Based Detection – Uses trained models to classify apps
🌐 Web Interface – Simple UI built using Django
📊 Prediction Results – Displays whether an app is safe or suspicious
🛠️ Technologies Used
Python
Django
Machine Learning (Scikit-learn / related libraries)
HTML, CSS, Bootstrap
🚀 How to Run the Project
1. Clone the repository
git clone https://github.com/Arjun-17-8-01/Adshield.git
cd Adshield
2. Install dependencies
pip install -r requirements.txt
3. Run the server
python manage.py runserver
4. Open in browser

Go to:

http://127.0.0.1:8000/
5. Upload APK
Use the interface to upload an APK file
View prediction results
📁 Project Structure
Adshield/
│
├── Project Code/
│   └── AD MANIPULATION/
│       ├── Deploy/        # Django web app
│       ├── models/        # ML models (.pkl)
│       ├── notebooks/     # Jupyter notebooks
│
├── requirements.txt
├── README.md
📌 Notes
Large APK datasets are not included in this repository
Pre-trained models are included for prediction
Ensure Python environment is properly configured
👨‍💻 Author

Developed as part of an academic project focused on detecting ad manipulation in Android applications using machine learning.
