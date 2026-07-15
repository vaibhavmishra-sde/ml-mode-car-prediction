ML Mode - Car Price Prediction

A machine learning web application that predicts the resale price of a used car based on its specifications. Built with Flask, scikit-learn, and a lightweight HTML/CSS/JS frontend, and deployable on Vercel.

 Live Demo: https://ml-mode-car-prediction.vercel.app/


📌 Overview

This project takes in details about a used car — such as its manufacturing year, kilometers driven, engine specs, and more — and returns an estimated market price using a pre-trained regression model. The backend is a Flask app that both serves the frontend pages and exposes a prediction API, making it a single self-contained service.


✨ Features


🔮 Predicts used car resale price from user-provided specifications
🌐 Simple multi-page frontend (Home, Predict, About, Contact, Team)
⚡ REST API endpoint (/api/predict) for programmatic access
🧠 Pre-trained scikit-learn model loaded via joblib
☁️ Ready for one-click deployment on Vercel



🛠️ Tech Stack

LayerTechnologyBackendPython, Flask, Flask-CORSMachine Learningscikit-learn, pandas, joblibFrontendHTML, CSS, JavaScriptDeploymentVercel


📁 Project Structure

ml-mode-car-prediction/
│
├── app.py                     # Flask app - routes + prediction API
├── requirements.txt           # Python dependencies
├── vercel.json                # Vercel deployment config
├── .gitignore
├── .vercelignore
│
└── projects/
    ├── frontend/               # Static frontend pages
    │   ├── index.html          # Home page
    │   ├── predict.html        # Prediction form
    │   ├── about.html          # About page
    │   ├── contact.html        # Contact page
    │   └── team.html           # Team page
    │
    └── model/
        └── car_price_model.pkl # Pre-trained ML model


⚙️ How It Works


The user fills in car details on the Predict page (year, kilometers driven, engine, power, etc.).
The frontend sends this data as a POST request to /api/predict.
The Flask backend:

Computes Car_Age from the given Year
Converts numerical fields (Year, Kms_Driven, Owner, Engine, Power, Efficiency, Present_Price, Seats) into the correct format
Feeds the data into the loaded scikit-learn model as a pandas DataFrame
Returns the predicted price as JSON



The frontend displays the predicted price to the user.



🚀 Getting Started

Prerequisites


Python 3.8+
pip


Installation

bash# Clone the repository
git clone https://github.com/Anu7276/ml-mode-car-prediction.git
cd ml-mode-car-prediction

# (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

Run the App Locally

bashpython app.py

The app will start on http://localhost:5000

RouteDescription/Home page/predictCar price prediction form/aboutAbout the project/contactContact page/teamTeam information/api/predictPOST endpoint for predictions (JSON)


🔌 API Usage

Endpoint: POST /api/predict

Request Body (JSON):

json{
  "Year": 2018,
  "Kms_Driven": 45000,
  "Owner": 0,
  "Engine": 1197,
  "Power": 82,
  "Efficiency": 18.6,
  "Present_Price": 6.5,
  "Seats": 5,
  "Fuel_Type": "Petrol",
  "Transmission": "Manual",
  "Seller_Type": "Individual"
}

Response:

json{
  "predicted_price": 4.75
}


☁️ Deployment (Vercel)

This project includes a vercel.json configuration file for direct deployment on Vercel.


Push your repository to GitHub.
Import the project into Vercel.
Vercel will automatically detect the Flask app and deploy it.



📦 Dependencies

flask
flask-cors
joblib
pandas
scikit-learn


🧑‍💻 Author

Anu7276
GitHub: @Anu7276


📄 License

This project currently has no license specified. Consider adding one (e.g., MIT) if you plan to open-source it fully.


🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to check the issues page if you want to contribute.
