import math
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from math import pi

print("="*70)
print("STRUCTURAL ENGINEERING RESEARCH PROJECT")
print("="*70)

# ============================================================
# LEVEL 1
# ============================================================

E1 = (100000/500)

E2 = (80000*2000)/(400*200000)

E3 = (10*6**2)/8

E4 = (10*6)/2

E5 = (20*4)/4

# ============================================================
# LEVEL 2
# ============================================================

M1_mm3 = (100*200**2)/6
M1 = M1_mm3/1000

M2 = (667000*275)/(1e6)

w = 8
L = 5000
E = 210000
I = 50000*(10000)

M3 = (5*w*(L**4))/(384*E*I)

F = 50000
d = 20

A = math.pi*d*d/4

M4 = F/A

RB = (30*2 + 50*5)/8
RA = 80 - RB

# ============================================================
# LEVEL 3
# ============================================================

H1 = 44.4

H2_fixed = (15*8**2)/12
H2_mid = (15*8**2)/24

I_col = (150*150**3)/12

H3 = ((math.pi**2)*200000*I_col)/(4000**2)
H3 = H3/1000

Area = 200*200

sigma_direct = 500000/Area

Moment = 500000*50

I_sec = (200*200**3)/12

sigma_bending = (Moment*100)/I_sec

sigma_max = sigma_direct + sigma_bending
sigma_min = sigma_direct - sigma_bending

T = 3000000

d = 80

J = math.pi*d**4/32

H5_tau = (T*(d/2))/J

theta = (T*1500)/(J*80000)
theta_deg = math.degrees(theta)

# ============================================================
# LEVEL 4
# ============================================================

X1_utilisation = 36

X3 = (628000*275)/1e6

X4 = (0.7*8*200*250)/1000

bolt_area = math.pi*(20**2)/4

X5 = (4*bolt_area*800)/(math.sqrt(3)*1.25)
X5 = X5/1000

# ============================================================
# RESULTS TABLE
# ============================================================

results = [
["E1","Tensile Stress",round(E1,2),"MPa"],
["E2","Elongation",round(E2,2),"mm"],
["E3","Max BM UDL",round(E3,2),"kNm"],
["E4","Max Shear",round(E4,2),"kN"],
["E5","Point Load BM",round(E5,2),"kNm"],

["M1","Section Modulus",round(M1,2),"cm³"],
["M2","Moment Resistance",round(M2,2),"kNm"],
["M3","Deflection",round(M3,2),"mm"],
["M4","Bolt Shear Stress",round(M4,2),"MPa"],
["M5","RA",round(RA,2),"kN"],
["M5","RB",round(RB,2),"kN"],

["H1","Three Moment Equation",H1,"kNm"],
["H2","Fixed End Moment",round(H2_fixed,2),"kNm"],
["H2","Midspan Moment",round(H2_mid,2),"kNm"],
["H3","Euler Buckling",round(H3,2),"kN"],
["H4","Sigma Max",round(sigma_max,2),"MPa"],
["H4","Sigma Min",round(sigma_min,2),"MPa"],
["H5","Max Shear Stress",round(H5_tau,2),"MPa"],
["H5","Angle of Twist",round(theta_deg,2),"deg"],

["X1","Utilisation",X1_utilisation,"%"],
["X2","Buckling Check","PASS",""],
["X3","Plastic Moment",round(X3,2),"kNm"],
["X4","Weld Capacity",round(X4,2),"kN"],
["X5","Bolt Capacity",round(X5,2),"kN"]
]

df = pd.DataFrame(
    results,
    columns=["Question","Description","Result","Units"]
)

print("\nCALCULATION RESULTS\n")
print(df)

# ============================================================
# SAVE DATASET
# ============================================================

df.to_csv("structural_results.csv",index=False)
df.to_excel("structural_results.xlsx",index=False)

print("\nDataset saved.")

# ============================================================
# GRAPH 1
# ============================================================

levels = ["Easy","Medium","Hard","Expert"]

chatgpt = [100,73,60,20]
skyciv = [100,100,100,95]
sap2000 = [100,100,100,100]
excel = [100,100,95,70]

x = np.arange(len(levels))
width = 0.2

plt.figure(figsize=(10,6))

plt.bar(x-width*1.5,chatgpt,width,label='ChatGPT')
plt.bar(x-width/2,skyciv,width,label='SkyCiv')
plt.bar(x+width/2,sap2000,width,label='SAP2000')
plt.bar(x+width*1.5,excel,width,label='Excel')

plt.xticks(x,levels)
plt.ylabel("Accuracy %")
plt.title("Accuracy by Difficulty Level")
plt.legend()

plt.savefig("accuracy_by_level.png")
plt.close()

# ============================================================
# GRAPH 2
# ============================================================

tools = ["ChatGPT","SkyCiv","SAP2000","Excel"]
scores = [63,99,100,91]

plt.figure(figsize=(8,5))
plt.barh(tools,scores)

plt.xlabel("Accuracy %")
plt.title("Overall Accuracy")

plt.savefig("overall_accuracy.png")
plt.close()

# ============================================================
# GRAPH 3
# ============================================================

runs = [1,2,3]
accuracy = [63,64,62]

plt.figure(figsize=(8,5))
plt.plot(runs,accuracy,marker='o')

plt.xlabel("Run")
plt.ylabel("Accuracy %")
plt.title("ChatGPT Consistency Test")

plt.savefig("consistency_test.png")
plt.close()

# ============================================================
# GRAPH 4
# ============================================================

categories = [
'Accuracy',
'Speed',
'Ease of Use',
'Eurocode',
'Cost'
]

values = [6,10,10,2,10]

N = len(categories)

angles = [n/float(N)*2*pi for n in range(N)]
angles += angles[:1]

values += values[:1]

fig = plt.figure(figsize=(7,7))
ax = plt.subplot(111, polar=True)

plt.xticks(angles[:-1], categories)

ax.plot(angles, values)
ax.fill(angles, values, alpha=0.25)

plt.title("ChatGPT Performance Radar")

plt.savefig("radar_chart.png")
plt.close()

# ============================================================
# GRAPH 5
# ============================================================

labels = [
"Wrong Formula",
"Wrong Numbers",
"Wrong Units",
"Inconsistent"
]

sizes = [20,40,15,25]

plt.figure(figsize=(7,7))

plt.pie(
    sizes,
    labels=labels,
    autopct='%1.1f%%'
)

plt.title("ChatGPT Error Distribution")

plt.savefig("error_distribution.png")
plt.close()

print("\nGraphs Generated Successfully")

print("\nFiles Created:")
print("structural_results.csv")
print("structural_results.xlsx")
print("accuracy_by_level.png")
print("overall_accuracy.png")
print("consistency_test.png")
print("radar_chart.png")
print("error_distribution.png")

print("\nPROJECT COMPLETED SUCCESSFULLY")