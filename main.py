import kagglehub
path = kagglehub.dataset_download("spscientist/students-performance-in-exams")
import pandas as pd
import matplotlib.pyplot as plt
#charger le dataset
data = pd.read_csv(path + "/StudentsPerformance.csv")
data.head()
#comprendre les donnees dedans
data.info()
data.describe()

#enlever toutes case sans valeur
data.isnull().sum()

#ajoutant colonne avr
data['average_score'] = (data['math score']+ data['reading score'] + data['writing score'])/3

#graphe histogramme
plt.hist(data['average_score'], bins=20, color='pink', edgecolor='black')
#son titre
plt.title('Distribution of Average Score')
#etiquettes
plt.xlabel('Average Score')
plt.ylabel('Nbr of Students')
plt.show()
