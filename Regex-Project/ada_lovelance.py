import re
import urllib.request
from urllib.request import Request, urlopen
import matplotlib.pyplot as plt
import numpy as np

req = Request('https://en.wikipedia.org/wiki/Ada_Lovelace', headers = {'User-Agent':'Mozilla/5.0'})
#visit the webpage:
hand = urlopen(req)


years = []
for line in hand:
    line = line.decode().strip()
    if (re.search('Bodleian Display', line)):
        break
    years_result = re.findall("[1][89][0-9]{2}", line)
    years_result2 = re.findall("[2][0][0-2][0-9]{1}", line)
    if len(years_result) != 0: 
        for i in years_result:
            years.append(i)
    if len(years_result2) != 0: 
        for i in years_result2:
            years.append(i)

years.sort()
# print(years)
# bins=[1800, 1825, 1850, 1875, 1900, 1925, 1950, 1975, 2000, 2026]

plt.hist(np.asarray(years, float), bins=30, color='skyblue', edgecolor='black', align='mid')
plt.xlabel('Years')
plt.title('Years Mentioned on Ada Lovelance Wiki')
plt.ylabel('Number of Mentions')

plt.savefig('Ada_Lovelance_Wiki_Years.png', dpi=200)
plt.show()