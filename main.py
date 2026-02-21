import pandas as pd
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Configuramos el estilo de los gráficos para que se vean más limpios
sns.set_theme(style="whitegrid")

def generar_dataset_habitos(n_registros=200):
    """
    Función para crear nuestros datos falsos (simulados) sobre los estudiantes.
    Generamos 200 registros con edades, sexo, horas de sueño, etc.
    """
    # Usamos una semilla para que los datos aleatorios sean siempre los mismos
    np.random.seed(42)
    
    # 1. Edades entre 18 y 27 años
    edad = np.random.uniform(18, 27, size=n_registros).round(1)
    
    # 2. Género: 55% femenino y 45% masculino (algo típico en algunas facultades)
    genero = np.random.choice(['Femenino', 'Masculino'], size=n_registros, p=[0.55, 0.45])
    
    # 3. Sueño: la mayoría duerme unas 6.5 horas
    # Usamos np.clip para que nadie duerma menos de 3 o más de 10 horas y sea realista
    horas_sueno = np.random.normal(6.5, 1.2, size=n_registros).round(1)
    horas_sueno = np.clip(horas_sueno, 3.0, 10.0)
    
    # Función auxiliar para ponerle una "etiqueta" a las horas de sueño
    def evaluar_calidad(horas):
        if horas < 5: 
            return 'Mala'
        elif horas < 6.5: 
            return 'Regular'
        elif horas < 8: 
            return 'Buena'
        else: 
            return 'Excelente'
        
    calidad_sueno = [evaluar_calidad(h) for h in horas_sueno]
    
    # 4. Alimentación y ejercicio
    # Comidas saludables a la semana (promedio 10)
    comidas_salud = np.random.poisson(10, size=n_registros)
    comidas_salud = np.clip(comidas_salud, 0, 21)
    
    # Ejercicio a la semana (la mayoría hace poco, algunos hacen mucho)
    actividad_fisica = np.random.exponential(2.5, size=n_registros).round(1)
    actividad_fisica = np.clip(actividad_fisica, 0, 15)
    
    # 5. Calculamos una nota promedio en base al azar, pero le sumamos nota si duermen o comen bien
    base_nota = np.random.normal(5.0, 0.6, size=n_registros)
    
    # Beneficio por dormir y comer mejor de lo habitual
    bonus_sueno = (horas_sueno - 6.5) * 0.15 
    bonus_comida = (comidas_salud - 10) * 0.05
    
    promedio = base_nota + bonus_sueno + bonus_comida
    promedio = np.clip(promedio, 1.0, 7.0).round(1) # Rango de notas de 1 a 7
    
    # Armamos la tabla final con pandas
    df = pd.DataFrame({
        'Edad': edad, 
        'Genero': genero, 
        'Horas_Sueno_Diario': horas_sueno,
        'Calidad_Sueno': calidad_sueno, 
        'Comidas_Salud_Semana': comidas_salud,
        'Horas_Actividad_Fisica_Semana': actividad_fisica, 
        'Promedio_Academico': promedio
    })
    
    return df

def lecciones_1_y_2(df):
    """
    Lección 1 y 2: Miramos las probabilidades de que pasen dos cosas:
    A: Que el estudiante duerma bien.
    B: Que tenga un promedio sobre 5.0.
    """
    print("\nLECCIONES 1 Y 2: PROBABILIDADES BÁSICAS")
    total_estudiantes = len(df)
    
    # Filtramos a los que cumplen las condiciones
    duermen_bien = df[df['Calidad_Sueno'].isin(['Excelente', 'Buena'])]
    buenas_notas = df[df['Promedio_Academico'] > 5.0]
    ambas_cosas = df[(df['Calidad_Sueno'].isin(['Excelente', 'Buena'])) & (df['Promedio_Academico'] > 5.0)]
    
    # Calculamos los porcentajes (probabilidades)
    prob_dormir_bien = len(duermen_bien) / total_estudiantes
    prob_buenas_notas = len(buenas_notas) / total_estudiantes
    prob_ambas = len(ambas_cosas) / total_estudiantes
    
    # Fórmula de la unión: P(A o B) = P(A) + P(B) - P(A y B)
    prob_alguna = prob_dormir_bien + prob_buenas_notas - prob_ambas
    
    print(f"Probabilidad de dormir bien: {prob_dormir_bien:.2f}")
    print(f"Probabilidad de tener promedio > 5.0: {prob_buenas_notas:.2f}")
    print(f"Probabilidad de que pasen ambas juntas: {prob_ambas:.2f}")
    print(f"Probabilidad de que pase al menos una de las dos: {prob_alguna:.2f}")

def leccion_3_distribuciones(df, folder_path):
    """
    Lección 3: Armamos los gráficos para ver qué forma tienen nuestros datos.
    Normal (sueño), Poisson (comidas) y Exponencial (deporte).
    """
    print("\nLECCIÓN 3: DISTRIBUCIONES (Creando el gráfico...)")
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # Gráfico de sueño (forma de campana)
    sns.histplot(df['Horas_Sueno_Diario'], kde=True, ax=axes[0], color='skyblue')
    axes[0].set_title('Horas de Sueño (Normal)')
    axes[0].set_xlabel('Horas de Sueño Diario')
    
    # Gráfico de comidas (conteos)
    sns.histplot(df['Comidas_Salud_Semana'], discrete=True, ax=axes[1], color='lightgreen')
    axes[1].set_title('Comidas Saludables (Poisson)')
    axes[1].set_xlabel('Comidas Saludables Semanales')
    
    # Gráfico de deporte (muy cargado a la izquierda)
    sns.histplot(df['Horas_Actividad_Fisica_Semana'], kde=True, ax=axes[2], color='salmon')
    axes[2].set_title('Deporte Semanal (Exponencial)')
    axes[2].set_xlabel('Horas Actividad Física Semanal')
    
    plt.tight_layout()
    
    # Guardamos la imagen en la carpeta
    ruta_grafico = os.path.join(folder_path, "L3 distribuciones.png")
    plt.savefig(ruta_grafico)
    plt.close()
    
    # Calculamos un ejemplo rápido con la distribución normal
    media = df['Horas_Sueno_Diario'].mean()
    desviacion = df['Horas_Sueno_Diario'].std()
    
    # Qué probabilidad hay de dormir menos de 6 horas teóricamente?
    prob_menos_6 = stats.norm.cdf(6, loc=media, scale=desviacion)
    
    print(f"Teóricamente, hay un {prob_menos_6:.1%} de probabilidad de que alguien duerma menos de 6 hrs.")
    print(f"El gráfico se guardó en: L3 distribuciones.png")

def leccion_4_tlc(df, folder_path):
    """
    Lección 4: Comprobamos el Teorema del Límite Central.
    Aunque el deporte es asimétrico, si tomamos muchas medias, la gráfica de las medias es una campana.
    """
    print("\nLECCIÓN 4: TEOREMA DEL LÍMITE CENTRAL (TLC)")
    poblacion = df['Horas_Actividad_Fisica_Semana']
    
    # Tomamos 1000 muestras de 35 alumnos y le sacamos el promedio a cada grupo
    medias_de_los_grupos = []
    for _ in range(1000):
        grupo = np.random.choice(poblacion, size=35, replace=True)
        medias_de_los_grupos.append(np.mean(grupo))
        
    # Dibujamos el antes y el después
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    sns.histplot(poblacion, kde=True, ax=axes[0], color='salmon')
    axes[0].set_title('Datos Originales (Exponencial)')
    axes[0].set_xlabel('Horas Actividad Física Semanal')
    
    sns.histplot(medias_de_los_grupos, kde=True, ax=axes[1], color='purple')
    axes[1].set_title('Promedios de los grupos (TLC = Campana)')
    axes[1].set_xlabel('Promedio de Horas')
    
    plt.tight_layout()
    ruta_grafico = os.path.join(folder_path, "L4 tlc.png")
    plt.savefig(ruta_grafico)
    plt.close()
    
    print("Como ves en el gráfico, el promedio de las muestras forma una campana perfecta.")
    print(f"El gráfico se guardó en: L4 tlc.png")

def leccion_5_intervalos(df):
    """
    Lección 5: Intervalos de confianza.
    Entre qué valores está la nota media "real" de todos los universitarios?
    """
    print("\nLECCIÓN 5: INTERVALOS DE CONFIANZA")
    
    # Tomamos una muestra de 100 alumnos
    n = 100
    muestra = df.sample(n=n, random_state=42)
    media_muestra = muestra['Promedio_Academico'].mean()
    
    # Error estándar
    error = muestra['Promedio_Academico'].std(ddof=1) / np.sqrt(n)
    
    print(f"Nuestra muestra de 100 alumnos tiene un promedio de {media_muestra:.2f}")
    print("Calculando dónde está el promedio real de toda la universidad:")
    
    # Calculamos para 90%, 95% y 99% de seguridad
    for certeza in [0.90, 0.95, 0.99]:
        t_crit = stats.t.ppf((1 + certeza) / 2, df=n-1)
        margen = t_crit * error
        print(f"Con {certeza*100:.0f}% de seguridad: entre {media_muestra - margen:.2f} y {media_muestra + margen:.2f}")

def leccion_6_test_hipotesis(df):
    """
    Lección 6: ¿El sueño afecta realmente el promedio? (Test de Hipótesis)
    Vamos a comparar las notas de los que duermen harto vs los que duermen poco.
    """
    print("\nLECCIÓN 6: TEST DE HIPÓTESIS")
    
    # Separamos a los estudiantes en dos grupos
    notas_duermen_bien = df[df['Horas_Sueno_Diario'] >= 7.0]['Promedio_Academico']
    notas_duermen_mal = df[df['Horas_Sueno_Diario'] < 7.0]['Promedio_Academico']
    
    # Hacemos una prueba "T" para ver si la diferencia es real o pura suerte
    t_stat, p_valor = stats.ttest_ind(notas_duermen_bien, notas_duermen_mal, equal_var=False)
    
    print(f"Promedio de los que duermen >= 7h: {notas_duermen_bien.mean():.2f}")
    print(f"Promedio de los que duermen < 7h:  {notas_duermen_mal.mean():.2f}")
    print(f"El 'P-Valor' (probabilidad de que esto sea casualidad) es: {p_valor:.4f}")
    
    # Nuestro límite clásico es 0.05 (5%)
    if p_valor < 0.05:
        print("Conclusión: La diferencia NO es casualidad. Dormir más horas SÍ mejora las notas (Rechazamos H0).")
    else:
        print("Conclusión: La diferencia es muy chica, podría ser casualidad. (No rechazamos H0).")

if __name__ == '__main__':
    # Esta es la parte principal que se corre al iniciar el archivo
    
    # Usaremos el directorio donde se ejecuta el script para guardar los archivos (CSV y gráficos)
    carpeta_trabajo = os.path.dirname(os.path.abspath(__file__)) if '__file__' in locals() else "."
    
    # 1. Creamos y guardamos el dataset simulado
    datos_estudiantes = generar_dataset_habitos()
    ruta_csv = os.path.join(carpeta_trabajo, "habitos_saludables_estudiantes.csv")
    datos_estudiantes.to_csv(ruta_csv, index=False)
    print("Datos generados y guardados en el archivo CSV.")
    
    # 2. Vamos pasando por cada lección para mostrar los resultados
    lecciones_1_y_2(datos_estudiantes)
    leccion_3_distribuciones(datos_estudiantes, carpeta_trabajo)
    leccion_4_tlc(datos_estudiantes, carpeta_trabajo)
    leccion_5_intervalos(datos_estudiantes)
    leccion_6_test_hipotesis(datos_estudiantes)
    