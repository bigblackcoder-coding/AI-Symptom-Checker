from flask import Flask, render_template, request

app = Flask(__name__)

def predict_disease(symptom):
    symptom = symptom.lower()

    if "fever" in symptom and "cough" in symptom:
        return "You may have Flu"
    elif "fever" in symptom:
        return "You may have Viral Fever"
    elif "cough" in symptom:
        return "You may have Cold or Flu"
    elif "headache" in symptom:
        return "You may have Migraine"
    elif "stomach" in symptom:
        return "You may have Gastric Issue"
    else:
        return "Consult a doctor"

@app.route('/', methods=['GET', 'POST'])
def home():
    result = ""
    if request.method == 'POST':
        symptom = request.form['symptom']
        result = predict_disease(symptom)
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)