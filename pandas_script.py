import pandas as pd
import re

# df=pd.read_csv('pokemon1_data.csv').tail(5)# read the last 5 rows of csv file

# df=pd.read_('pokemon_data.xlsx').tail(5)# read the last 5 rows of excel file
# print(df)

df=pd.read_csv('pokemon_data.txt', delimiter='\t')
# print(df[['Name','HP']][0:100])# print multiple columns
# print(df.iloc[1])# print a row

# print(df.iloc[1:10])# print a row

# print(df.iloc[4,2])# print a specific location
# for index,row in df.iterrows():# print all rows
#     print(index,row)

# print(df.loc[df['Type 1']=='Grass'])# print a specific location   

# print(df.describe())# print the statistics of the data

# print(df.sort_values(['Type 1','HP'],ascending=[1,0]))# sort the data by type 1 and HP

# df['add']=df['HP']+df['Attack']+df['Defense']+df['Sp. Def']+df['Sp. Atk']+df['Speed']# add a new column

# print(df.sort_values(['add'],ascending=[0]))# sort the data by add

# df['add']=df.iloc[:,4:10].sum(axis=1)# add a new column and : means all rows and 4:10 means columns 4 to 9 and axis=1 means add all columns

# order=df.groupby(['Type 1']).mean().sort_values(['HP'],ascending=[0])# group the data by type 1 and find the mean of each column and sort by HP
# print(order)

# cols=list(df.columns)
# df=df[cols[2:4]+[cols[-1]]+cols[4:8]]# change the order of columns
# print(df) 

# df.loc[(df['Type 1'] == 'Grass') & (df['HP'] > 50), 'Type 1'] = 'Sap' # change the value of a column based on multiple conditions
# print(df)   

# df.to_csv('modified.csv',index=False)# save the data to a csv file

# df.to_excel('modified.xlsx',index=False)# save the data to an excel file

# df.to_csv('modified.txt',index=False,sep='\t')# save the data to a txt file

# df.loc[(df['Type 1'] == 'Sap') | (df['Type 2'] == 'Fairy'), 'HP'] += 100# filter the data based on multiple conditions and change the value of a column name HP by adding 100
# new=df.loc[(df['Type 1'] == 'Sap') | (df['Type 2'] == 'Fairy')]
# print(new.head(50)) 

# df.loc[df['Name'].str.contains('Mega'), 'Name'] = 'Mega' # change the value of a column based on a condition
# print(df)  

# filtered_df = df.loc[df['Name'].str.contains('saur')] # filter the data based on a condition
# print(filtered_df)

# notmega=df.loc[~df['Name'].str.contains('Mega')] # filter the data based on a condition
# print(notmega)

# df.loc[df['Type 1'].str.contains('fire|grass',flags=re.I,regex=True)]# filter the data based on a condition using regular expression and flags=re.I means ignore case regex=True means use regular expression
# print(df)

# filtered_df = df.loc[df['Name'].str.contains('pi[a-z]*', flags=re.I, regex=True)] # filter the data based on a condition using regular expression
# print(filtered_df)

# filtered_df = df.loc[df['Name'].str.contains('^Pi[a-z]*', flags=re.I, regex=True)] # filter the data based on a condition using regular expression
# print(filtered_df)

# df.loc[df['Type 1']=='Normal',['HP','Attack']]+=[100,100]# filter the data based on a condition and change the value of multiple columns
# a=df.loc[df['Type 1']=='Normal']
# print(a)


# print(df.groupby(['Name']).count())
# print(df.groupby(['Name']).sum())# group the data by name and sum the values of HP,Attack,Defense,Sp. Atk,Sp. Def,Speed
df['count']=1
cont = df.groupby(['Name']).count()['count']
print(cont)