#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
df=pd.read_csv(r"C:\Users\Yashika\Downloads\archive (1)\student_depression_dataset.csv")


# In[2]:


df


# In[149]:


df.info()


# In[3]:


df.isnull().sum()


# In[4]:


df["Family History of Mental Illness"].unique


# In[4]:


df["Profession"].unique


# In[101]:


df[df["Profession"].isnull()]


# In[102]:


df["Dietary Habits"].unique()


# In[5]:


df["Profession"].unique()


# In[6]:


df["Degree"].unique()


# In[154]:


df["Profession"].isnull().sum()


# In[7]:


profession_to_qualifications = {
    'Pharmacist': ['B.Pharm', 'M.Pharm'],
    'Scientist': ['BSc', 'MSc', 'PhD'],
    'Teacher': ['B.Ed', 'M.Ed', 'Class 12'],
    'Civil Engineer': ['BE', 'B.Tech', 'ME', 'M.Tech'],
    'Doctor': ['MBBS', 'MD'],
    'Lawyer': ['LLB', 'LLM'],
    'Architect': ['B.Arch'],
    'UX/UI Designer': ['BCA', 'MCA'],
    'Manager': ['MBA', 'BBA'],
    'Content Writer': ['BA', 'MA'],
    'Accountant': ['B.Com', 'M.Com'],
    'Chef': ['BHM', 'MHM'],
    'Entrepreneur': ['Others'],
    'Student': ['Class 12','PhD','BSc','B.Ed']
}


# In[8]:


for prof,deg in profession_to_qualifications.items():
    df["Profession"] = np.where(
        df["Profession"].isnull() & df["Degree"].isin(deg),
        prof,
        df["Profession"]
    )


# In[9]:


for prof, deg in profession_to_qualifications.items():
    df["Degree"]=np.where(df["Degree"].isnull() & (df["Profession"]==prof),deg[0],df["Degree"])


# In[10]:


for prof, deg in profession_to_qualifications.items():
    print(deg[0])


# In[11]:


d_Max=df.groupby('Profession')["Work/Study Hours"].max()


# In[12]:


d_Max


# In[13]:


df["Work/Study Hours"]=df["Work/Study Hours"].fillna(df.groupby("Profession")["Work/Study Hours"].transform("max"))


# In[16]:


df


# In[14]:


df.dropna(subset=["Study Satisfaction"],inplace=True)


# In[15]:


df


# In[16]:


import pandas as pd
import matplotlib.pyplot as plt



# Clean Degree column (remove extra quotes)
df['Degree'] = df['Degree'].str.strip("'")

# Count each degree
degree_counts = df['Degree'].value_counts()

# Plot simple bar chart
plt.bar(degree_counts.index, degree_counts.values)
plt.xticks(rotation=90)
plt.title('Degree Distribution')
plt.xlabel('Degree')
plt.ylabel('Count')
plt.tight_layout()
plt.show()


# In[17]:


import pandas as pd
import matplotlib.pyplot as plt

# Clean Degree column
df['Degree'] = df['Degree'].str.strip("'")

# Get top 4 most common degrees
top_degrees = df['Degree'].value_counts().nlargest(4)

# Plot pie chart
plt.figure(figsize=(6, 6))
plt.pie(top_degrees.values, labels=top_degrees.index, autopct='%1.1f%%')
plt.title('Top 4 Degrees (Pie Chart)')
plt.tight_layout()
plt.show()


# In[19]:


df.to_csv(r"C:\Users\Yashika\Downloads\archive (1)\student_depre_dataset.csv")


# In[ ]:




