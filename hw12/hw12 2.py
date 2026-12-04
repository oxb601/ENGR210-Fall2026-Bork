import pandas as pd

df=pd.read_csv("DO vs T and salinity(in).csv")

temps=df.iloc[:,0].tolist()

salinities=[0,10,20]

do_data=[]

for i in range(len(df)):
    row=[
        df.iloc[i,1],
        df.iloc[i,2],
        df.iloc[i,3]]
    do_data.append(row)
    
def interpolation(t,s,temp_data,sal_data,do_table):
    for i in range(len(temp_data)-1):
        if temp_data[i]<=t<=temp_data[i+1]:
            t1=temp_data[i]
            t2=temp_data[i+1]
            it=i
    for j in range(len(sal_data)-1):
        if sal_data[j]<=s<=sal_data[j+1]:
            s1=sal_data[j]
            s2=sal_data[j+1]
            iS=j
    q11=do_table[it][iS]
    q21=do_table[it+1][iS]
    q12=do_table[it][iS+1]
    q22=do_table[it+1][iS+1]
    
    r1=q11+(q21-q11)*(t-t1)/(t2-t1)
    r2=q12+(q22-q12)*(t-t1)/(t2-t1)
    do=r1+(r2-r1)*(s-s1)/(s2-s1)
    
    return do
