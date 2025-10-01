from  flask import Flask,request,app,render_template
from flask import Response
import pickle
import numpy as np
import pandas as pd

app =Flask(__name__)

scaler =pickle.load(open('Model/StandardScaler.pkl','rb'))
model =pickle.load(open('Model/modelForPrediction.pkl','rb'))

#root for homepage

@app.route('/')

def index():
    return render_template('index.html')


if __name__=="__main__":
    app.run(debug=True)