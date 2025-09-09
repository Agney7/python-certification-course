import pandas as pd
s=pd.Series([1,2,3,4,5,6])
print(s) 



data = {"name":["Naji","Kishore","Agney","Aswanth","Vishnu","Hrishi","Shamil",'Nivi'],"age":[21,20,22,21,None,22,22,22]}
df =pd.DataFrame(data)
print(df.head(2))                                                                                               
print(df.head(3))
print(df.tail(5))
print(df.tail(4))                                                                                       
print(df.info) 
df.iloc(0)                                                                              
print(df.describe())
print(df.columns)
print(df.shape)
print(df.loc[0])
print(df.loc[2,"name"])
print(df.iloc[1,0])
print(df.iloc[:,0:2]) 
print(df.isnull())
df.dropna() 
print(df)
df['age'].fillna(df['age'].mean(),inplace=True)
print(df)                                                                                                  
                                                                                               
                                                                                                                                                                                                                                                                                                              
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                               
                                                                                