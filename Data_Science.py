import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


pd.set_option('display.max_columns', None)  # Tüm sütunları gösterir
pd.set_option('display.max_rows', None)     # Tüm satırları gösterir


# read of the data
data = pd.read_csv("pokemon.csv")

#data info

'''

print("data info : " , data.info())
#data head
print(data.head(10))

# correlation map
# Sadece sayısal sütunları seç
numerical_data = data.select_dtypes(include=['int64', 'float64'])

# Korelasyon matrisini hesapla
correlation_matrix = numerical_data.corr()

# Korelasyon matrisini yazdır
print("Datalar arasındaki ilişki:", correlation_matrix)

f,ax = plt.subplots(figsize = (18,18))
sns.heatmap(correlation_matrix, annot=True, linewidths=5 , fmt=".1f", ax=ax)
plt.show()

'''

# Hız ve Defans Arasındaki ilişikiyi önce line şeklinde sonra yeşil renkte(g) sonra Label isimlendirmesi yaptık line genişliği ve alpha ile line saydamlığını ayarladık gridler koyarak daha kolay anlaşılabilir yaptık en son olarak line stil olarak nasıl olacağını belirledik.

'''
data.Speed.plot(kind="line", color = "g", label= "Speed", linewidth = 1, alpha= 0.5, grid = True, linestyle = ":")
data.Defense.plot(kind="line", color = "r", label="Defense",linewidth = 1 , alpha = 0.5, grid=True, linestyle = "-.")
plt.xlabel("Pokemon's")
plt.ylabel("Values")
plt.title("Speed and Defense with Relation Pokemon's")
plt.show()
'''

'''
data.plot(kind="scatter", x="Attack", y="Defense", alpha=0.5,color="r")
plt.xlabel("Attack")
plt.ylabel("Defense")
plt.title("The relationship between attack and defense")
plt.show()
'''



'''
data.Speed.plot(kind="hist", bins=50, figsize=(12,15))
plt.xlabel("Pokemon's")
plt.ylabel("Speed's")
plt.title("Pokemon's Speed Graphic")
plt.show()
'''


'''
data.Speed.plot(kind="hist", bins=50)
plt.clf()
'''

#Dictionary

'''
dictionary = {"spain": "madrid", "TR": "bursa"}
print("Sozluk Anahtarlari : ", dictionary.keys())
print("Sozluk Degerleri : " , dictionary.values())


dictionary["spain"] = "barcelona"
print("Sozluk Guncellendi : ",dictionary)

dictionary["france"] = "paris"
print("Fransa Eklendi : ", dictionary)

del dictionary["spain"]
print("Silindi : " , dictionary)

print("Fransa Var mi Yok MU ? - > " , 'france' in dictionary)

dictionary.clear()
print("Sozluk Temizlendi!", dictionary)

del dictionary
#print(MemoryError , " Sozluk Bellekte Bulunamadi")
print(NameError , "Tanimli isim bulunamadi!")

'''
#Pandas

'''

series = data["Defense"]
print("Series - > " , type(series))

data_frame = data[["Defense"]]
print("Data_Frame - > " , type(data_frame))
'''

# logic, control flow and filtering

'''x = data["Defense"] > 200
print("Defans Degeri 200'den Buyuk Olan Pokemonlar\n",data[x])


y = data[np.logical_and((data["Defense"] > 200) , (data["Attack"] > 100) )]
print(y)

# Aynı anlama gelen fakat np.logical_and kullanmadan

z = data[(data['Defense']>200) & (data['Attack']>100)]
print(z)'''


#LAMBDA FUNCTİON(SHORT WAY)

'''
squares = lambda x: x**2
print("Short Way Fonksiyon " , squares(4))

def squareL(x):
    return x ** 2
print("Long Way Fonksiyon " , squareL(4))
'''

#ANONYMOUS FUNCTİON

'''
number_list = [1,2,3]
y = map(lambda x: x ** 2 , number_list)
print(list(y))
'''


# List Comprehension

'''
num1 = [1,2,3]
num2 = [i ** 2 for i in num1]
print(num2)


firstList = [5,10,15]
secondList = [i ** 2 if i== 10 else i-5 if i < 7 else i + 5 for i in firstList]
print(secondList)


thresold = sum(data.Speed)/len(data.Speed)
data["speed_level"] = ["high" if i > thresold else "low" for i in data.Speed]
print(data.loc[:10,["speed_level","Speed"]])

'''

# EXPLORATORY DATA ANALYSIS

'''
print(data["Type 1"].value_counts(dropna=False)) # Type 1 kolonu altındaki başlıklardan toplamda kaç tane olduğunu yazdırdık (dropna=False) dediğimiz ifade ise NaN değerlerinden kaç tane olduğunu göstermesini kapatıyoruz True dersek kaç tane NaN olduğunu gösterir.

print(data.describe()) # Değerleri gösterir.(ortalama , standart sapma vs.)
'''

# VISUAL EXPLORATORY DATA ANALYSIS

'''
data.boxplot(column="Attack", by="Legendary")
plt.show()
'''

# TIDY DATA


'''
data_new = data.head()

melted = pd.melt(frame=data_new, id_vars="Name", value_vars=["Attack","Defense"])
print(melted)

'''

# PIVOTING DATA 
'''
data_new = data.head()

melted = pd.melt(frame=data_new, id_vars="Name", value_vars=["Attack","Defense"])
melted1 = melted.pivot(index = 'Name', columns = 'variable',values='value')
print(melted1)

'''

# CONCATENATING DATA

''' 
data1 = data.head() # ilk 5
data2 = data.tail() # son 5

conc_data_row = pd.concat([data1,data2], axis=0, ignore_index=True)
print(conc_data_row)

'''

'''
data1 = data['Attack'].head()
data2= data['Defense'].head()
conc_data_col = pd.concat([data1,data2],axis =1) # axis = 1 : adds dataframes in column
print(conc_data_col)

'''

# DATA TYPES
'''
data['Type 1'] = data['Type 1'].astype('category')
data['Speed'] = data['Speed'].astype('float')
print(data.dtypes)

'''


# MISSING DATA and TESTING WITH ASSERT
'''
data.info()

x = data["Type 2"].value_counts(dropna=False)
print(x)

data1 = data

data1["Type 2"].dropna(inplace=True)

assert 1 == 1

#assert  data['Type 2'].notnull().all()

#data["Type 2"].fillna('empty',inplace = True)

#assert  data['Type 2'].notnull().all()

assert data.Speed.dtypes == np.int64

'''


# BUILDING DATA FRAMES FROM SCRATCH
'''

country = ["Spain","France","Turkiye"]
population = ["1200", "1500", "2000"]
height = ["100","200","300"]
list_label = ["country","population","height"]
list_col = [country,population,height]
list_zipped = list(zip(list_label,list_col))
data_dict = dict(list_zipped)
df = pd.DataFrame(data_dict)
df["Capital"] = ["madrid","paris","bursa"]


df['population'] = df['population'].astype('float64')
df['height'] = df['height'].astype('float64')
print(df)
print(df.dtypes)

data1 = df.loc[:,["population","height"]]
data1.plot()
data1.plot(subplots = True)
#data.plot(kind="scatter", x="Attack", y="Defense")
data.plot(kind="hist", x="Attack", y="Defense", bins = 50, range=(0 ,250), cumulative = True)
plt.show()


'''
