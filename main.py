import joblib
import numpy as np

# Load artifacts (no training needed)
nb_model = joblib.load("naive_bayes_model.pkl")
scaler    = joblib.load("scaler.pkl")
le        = joblib.load("label_encoder.pkl")

def recommend_crop(N, P, K, temperature, humidity, ph, rainfall):
    """
    Returns the recommended crop name given soil and climate parameters.
    
    Parameters:
        N           : Nitrogen content in soil (mg/kg)
        P           : Phosphorus content in soil (mg/kg)
        K           : Potassium content in soil (mg/kg)
        temperature : Temperature in °C
        humidity    : Relative humidity in %
        ph          : pH value of soil
        rainfall    : Rainfall in mm
    
    Returns:
        crop (str)  : Recommended crop name
    """
    features = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
    features_scaled = scaler.transform(features)
    prediction = nb_model.predict(features_scaled)
    crop = le.inverse_transform(prediction)[0]
    return crop

# Example usage
crop = recommend_crop(N=90, P=42, K=43, temperature=20.87, humidity=82.0, ph=6.5, rainfall=202.93)
print(f"Recommended Crop: {crop}")