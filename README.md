# Mobile Price Prediction Flask App

A web application built with Flask that predicts the price of a mobile phone based on various features. This project demonstrates the use of machine learning for regression tasks and provides a user-friendly interface for price prediction.

## Features

- Predict the price of a mobile phone using machine learning.
- Simple web interface for inputting mobile specifications.
- Model training and prediction pipeline included.
- Easily extensible for more features or other regression tasks.

## Table of Contents

- [Demo](#demo)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Model Training](#model-training)
- [Contributing](#contributing)
- [License](#license)


## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Prethyenkha/Mobile-Price-Prediction-Flask-App.git
   cd Mobile-Price-Prediction-Flask-App
   ```

2. **Create and activate a virtual environment (optional but recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Train the model (if not already trained)**
   ```bash
   python train_model.py
   ```

## Usage

1. **Start the Flask app**
   ```bash
   python app.py
   ```

2. **Open your browser and navigate to**
   ```
   http://127.0.0.1:5000/
   ```

3. **Enter the mobile phone features and get the predicted price.**

## Project Structure

```
Mobile-Price-Prediction-Flask-App/
├── app.py                 # Main Flask application
├── model.ipynb         # Model training script
├── model.pkl              # Trained machine learning model (generated after running train_model.py)
├── requirements.txt       # Python dependencies
├── static/                # Static files (CSS, images, etc.)
├── templates/             # HTML templates for Flask
└── README.md              # Project documentation
```

## Model Training

- The `train_model.py` script loads the dataset, trains a regression model (such as Linear Regression, RandomForest, etc.), and saves the trained model as `model.pkl`.
- You can retrain the model with new data by updating the dataset and running the script again.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for suggestions, improvements, or bug fixes.

1. Fork the repository.
2. Create your feature branch: `git checkout -b feature/YourFeature`
3. Commit your changes: `git commit -am 'Add some feature'`
4. Push to the branch: `git push origin feature/YourFeature`
5. Open a pull request.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

Feel free to customize this README as per your project's requirements!
