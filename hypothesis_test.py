import pandas as pd,numpy as np
from scipy import stats
d=pd.read_excel('ApexPlanet_DataAnalytics_Dataset_1.xlsx')
d['Order_Date']=pd.to_datetime(d.Order_Date)
d.insert(0,'Record_ID',range(1,len(d)+1))
d['Order_ID_Conflict']=d.Order_ID.duplicated(keep=False)
d['Age_Missing']=d.Age.isna(); d['Age']=d.Age.fillna(d.Age.median()).astype(int)
d['City']=d.City.fillna('Unknown')
d['Age_Group']=pd.cut(d.Age,[17,25,35,45,55,65],labels=['18-25','26-35','36-45','46-55','56-65'])
d['Month']=d.Order_Date.dt.strftime('%Y-%m')
d.to_csv('cleaned_sales_data.csv',index=False)
T=d.Total_Sales.sum(); print('total',T,'orders',len(d),'aov',d.Total_Sales.mean(),'median',d.Total_Sales.median(),'units',d.Quantity.sum(),'cust',d.Customer_ID.nunique())
for c in ['Category','Product','City','Gender','Age_Group','Month']:
    g=d.groupby(c,observed=True).Total_Sales.agg(['sum','count','mean']); g['share']=g['sum']/T*100; print(g.round(1).to_string())
print(d[d.Order_Date>='2026-01-01'].shape, d[['Age','Quantity','Unit_Price','Total_Sales']].corr().round(3))
a=d[d.Category=='Electronics'].Total_Sales; b=d[d.Category!='Electronics'].Total_Sales
r=stats.ttest_ind(a,b,equal_var=False); ci=r.confidence_interval()
sp=np.sqrt((a.var()/len(a))+(b.var()/len(b)))
print(len(a),a.mean(),a.std(),len(b),b.mean(),b.std(),a.mean()-b.mean(),r.statistic,r.pvalue,r.df,ci,'mde80',2.8*sp,'d',(a.mean()-b.mean())/d.Total_Sales.std())
print('mw',stats.mannwhitneyu(a,b).pvalue)
print('kw cat',stats.kruskal(*[g.Total_Sales for _,g in d.groupby('Category')]).pvalue,'city',stats.kruskal(*[g.Total_Sales for _,g in d.groupby('City')]).pvalue)
