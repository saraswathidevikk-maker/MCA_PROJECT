import numpy as np
import pandas as pd
#import matplotlib.pyplot as plt

def get_ml_score(data_path, in_set):
  ds = pd.read_csv(data_path)#'/content/ml_dataset/height_weight.csv')
  print(ds.head())
  print(ds.info())
  #return ''
  #Unit Weight (kN/m³),Cohesion (kPa),Internal Friction Angle (°),Slope Angle (°),Slope Height (m),Pore Water Pressure Ratio,Reinforcement Type,Reinforcement Numeric,Factor of Safety (FS)

  h = ds[['Unit Weight (kN/m³)','Cohesion (kPa)','Internal Friction Angle (°)',
          'Slope Angle (°)','Slope Height (m)','Pore Water Pressure Ratio',
          'Reinforcement Type','Reinforcement Numeric']]
  h = h.drop('Reinforcement Type', axis=1)
  w = ds['Factor of Safety (FS)']
  print(h.head())
  print(w.head())


  # #Creating linear gression model
  from sklearn.linear_model import LinearRegression
  model = LinearRegression()

  model.fit(h.values,w) # h is the data to be trained and expects a 2d array, w is output
  print('Training Done')

  result = model.predict([in_set])
  print(result[0])
  return result[0]
#18.745401188473625,21.81383683100143,38.24995777474926,41.907228418608696,18.451041854198742,0.8472365776964198,Drainage,3,2.613691702557488
 
input_set = [18.745401188473625,21.81383683100143,38.24995777474926,41.907228418608696,18.451041854198742,0.8472365776964198,3]
#result = get_ml_score('slope_stability_dataset.csv', input_set)
#print(result)