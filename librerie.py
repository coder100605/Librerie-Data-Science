#crea array con numeri da 1 a 10, calcola quadrati e cubi, organizza dati in un DataFrame e visualizza un grafico a linee.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arr = np.arange(1,11)
quadrati = arr**2
cubi = arr**3
df = pd.DataFrame({
    
    "Numero": arr,
    "Quadrato": quadrati,
    "Cubo": cubi

})

print(df)

plt.plot(df["Numero"], df["Quadrato"], label = "Quadrati")
plt.plot(df["Numero"], df["Cubo"], label = "Cubi")
plt.xlabel("Numero")
plt.ylabel("Valore")
plt.title("Quadrati e Cubi")
plt.legend()
plt.show()


arr1 = np.arange(1,31)
arr2 = np.random.randint(1, 101, size=30)
df1 = pd.DataFrame({

    "Data": arr1,
    "Valore": arr2
})

plt.plot(df1["Data"], df1["Valore"], label = "Valore nel tempo")
plt.xlabel("Data")
plt.ylabel("Valore")
plt.legend()
plt.show()