import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly
import plotly.express as px
import plotly.graph_objects as go

data=pd.read_csv(r"C:\Users\mbnrs\OneDrive\Documents\Jetlearn\DataScience\DataScience-12\Exam_Score_Prediction.csv")
print(data.head())
print()
print(data.info())
print()

data=data["study_hours","class_attendance","sleep_quality","exam_difficulty","exam_score"]
data.columns=('Study Hours','Attendance','Sleep Quality''Difficulty','Score')

top_hours=pd.DataFrame(data.groupby('score')['Study Hours']sum().nlargest(10).sort_values(ascending=False))
f1=px.scatter(top_hours,x=top_hours.index,y='Study Hours',size='Study Hours',size_max=120,color=top_hours.index,title='Top scores by Study Hours')
f1.write_html('F1.html', auto_open=True)

top_attendance=pd.DataFrame(data.groupby('score')['Attendance']sum().nlargest(10).sort_values(ascending=False))
f2=px.scatter(top_hours,x=top_hours.index,y='Attendance',size='Attendance',size_max=120,color=top_hours.index,title='Top scores by Attendance')
f2.write_html('F2.html', auto_open=True)

top_attendance=pd.DataFrame(data.groupby('score')['Attendance']sum().nlargest(10).sort_values(ascending=False))
f3=px.scatter(top_hours,x=top_hours.index,y='Attendance',size='Attendance',size_max=120,color=top_hours.index,title='Top scores by Attendance')
f3.write_html('F2.html', auto_open=True)