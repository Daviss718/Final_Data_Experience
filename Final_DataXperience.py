import matplotlib.pyplot as plt
import pandas as pd

# Ruta del archivo CSV
url = "https://raw.githubusercontent.com/Daviss718/DataXperience/refs/heads/main/price_of_healthy_diet_clean%20(1).csv"

# Cargar dataset
df = pd.read_csv(url)

# Ver las primeras filas
print(df.head())

# Ver tamaño del dataset
print("Filas y columnas:", df.shape)

# Ver nombres de columnas
print("Columnas:")
print(df.columns)

# Ver tipos de datos
print("Tipos de datos:")
print(df.dtypes)

# Resumen general
print("Información general:")
print(df.info())


url = "https://raw.githubusercontent.com/Daviss718/DataXperience/refs/heads/main/price_of_healthy_diet_clean%20(1).csv"
df = pd.read_csv(url)

# Contar valores nulos por columna
print("Valores nulos por columna:")
print(df.isnull().sum())

# Contar duplicados completos
print("Número de filas duplicadas:", df.duplicated().sum())

# Verificar duplicados por país y año
duplicados_pais_anio = df.duplicated(subset=["country", "year"]).sum()
print("Duplicados por país y año:", duplicados_pais_anio)


url = "https://raw.githubusercontent.com/Daviss718/DataXperience/refs/heads/main/price_of_healthy_diet_clean%20(1).csv"
df = pd.read_csv(url)

# Convertir columnas numéricas si es necesario
columnas_numericas = [
    "year",
    "cost_healthy_diet_ppp_usd",
    "annual_cost_healthy_diet_usd",
    "cost_vegetables_ppp_usd",
    "cost_fruits_ppp_usd",
    "total_food_components_cost"
]

for col in columnas_numericas:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print(df[columnas_numericas].dtypes)


url = "https://raw.githubusercontent.com/Daviss718/DataXperience/refs/heads/main/price_of_healthy_diet_clean%20(1).csv"
df = pd.read_csv(url)

# Calcular promedio global por año
avg_year = df.groupby("year")["cost_healthy_diet_ppp_usd"].mean()

print("Promedio global por año:")
print(avg_year)

# Graficar
plt.figure(figsize=(8, 5))
plt.plot(avg_year.index, avg_year.values, marker="o")
plt.title("Promedio global del costo de dieta saludable por año")
plt.xlabel("Año")
plt.ylabel("Costo promedio (PPP USD)")
plt.xticks(avg_year.index)
plt.grid(True)
plt.show()


url = "https://raw.githubusercontent.com/Daviss718/DataXperience/refs/heads/main/price_of_healthy_diet_clean%20(1).csv"
df = pd.read_csv(url)

# Obtener último año disponible
last_year = df["year"].max()

# Filtrar último año
df_last = df[df["year"] == last_year]

# Calcular promedio por región
avg_region = df_last.groupby("region")["cost_healthy_diet_ppp_usd"].mean()

print("Último año disponible:", last_year)
print("Promedio por región:")
print(avg_region)

# Graficar
plt.figure(figsize=(8, 5))
plt.bar(avg_region.index, avg_region.values)
plt.title(f"Costo promedio por región en {last_year}")
plt.xlabel("Región")
plt.ylabel("Costo promedio (PPP USD)")
plt.xticks(rotation=45)
plt.show()


url = "https://raw.githubusercontent.com/Daviss718/DataXperience/refs/heads/main/price_of_healthy_diet_clean%20(1).csv"
df = pd.read_csv(url)

# Tomar valores no nulos
cost_values = df["cost_healthy_diet_ppp_usd"].dropna()

print("Resumen estadístico:")
print(cost_values.describe())

# Graficar histograma
plt.figure(figsize=(8, 5))
plt.hist(cost_values, bins=20, edgecolor="black")
plt.title("Distribución del costo de dieta saludable")
plt.xlabel("Costo (PPP USD)")
plt.ylabel("Frecuencia")
plt.show()


url = "https://raw.githubusercontent.com/Daviss718/DataXperience/refs/heads/main/price_of_healthy_diet_clean%20(1).csv"
df = pd.read_csv(url)

# Obtener regiones
regions = df["region"].dropna().unique()

# Crear lista de datos por región
data_box = [df[df["region"] == r]["cost_healthy_diet_ppp_usd"].dropna()
            for r in regions]

print("Cantidad de datos por región:")
for r, s in zip(regions, data_box):
    print(r, "->", len(s))

# Graficar boxplot
plt.figure(figsize=(8, 5))
plt.boxplot(data_box, labels=regions)
plt.title("Comparación del costo por región")
plt.xlabel("Región")
plt.ylabel("Costo (PPP USD)")
plt.xticks(rotation=45)
plt.show()
