import duckdb

def main():
    print("🔍 Conectando al Data Warehouse...\n")
    
    # 1. Abrimos la conexión a tu base de datos
    con = duckdb.connect("f1_database.db")
    
    # 2. Escribimos nuestra consulta en SQL puro
    query = """
    SELECT 
        driverRef AS Piloto,
        SUM(points) AS Puntos_Totales,
        COUNT(raceId) AS Carreras_Disputadas
    FROM resultados_pilotos
    GROUP BY Piloto
    ORDER BY Puntos_Totales DESC
    LIMIT 10;
    """
    
    # 3. Ejecutamos el SQL y le pedimos que nos lo devuelva como tabla de Polars (.pl())
    resultado = con.execute(query).pl()
    
    print("🏆 TOP 10 PILOTOS CON MÁS PUNTOS EN LA HISTORIA:")
    print(resultado)
    
    # Cerramos la conexión (buenas prácticas)
    con.close()

if __name__ == "__main__":
    main()