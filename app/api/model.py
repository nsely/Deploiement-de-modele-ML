import pickle

"""_summary_
Load model and make predictions
 """
model_name = 'model_file/diabetes_model_v4.pkl'
loaded_model = pickle.load(open(model_name, 'rb'))


def predict_proba(new_data):
    """
    Predict the class of a given input with the corresponding probability
    """
    prediction = int(loaded_model.predict(new_data)) # Retourne la classe
    probability        = loaded_model.predict_proba(new_data) # Retourne la probabilité
    probability        = probability[0][prediction]
    return prediction, probability
    
