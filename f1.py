import polars as pl
import duckdb

def main():
    print("🏎️ Iniciando el pipeline de datos de F1...")
    
    try:
        # 1. EXTRACCIÓN
        print("📥 Leyendo datos desde los CSV...")
        
        # 🛠️ NUEVO PARCHE: Le decimos que "\N" significa dato vacío (Null)
        drivers = pl.scan_csv(
            "data/drivers.csv",
            null_values=["\\N"]
        )
        
        # Mantenemos el parche de los puntos y añadimos el de los nulos
        results = pl.scan_csv(
            "data/results.csv",
            schema_overrides={"points": pl.Float64},
            null_values=["\\N"]
        )
        
        # 2. TRANSFORMACIÓN
        print("⚙️ Cruzando tablas (Join)...")
        df_processed = (
            results
            .join(drivers, on="driverId", how="left")
            .select([
                "raceId",
                "driverRef", 
                "number",    
                "position",  
                "points"     
            ])
            .collect() 
        )
        
        print("\n✅ Transformación completada. Primeras 5 filas:")
        print(df_processed.head(5))
        
        # 3. CARGA (Guardar en DuckDB)
        print("\n💾 Guardando en el Data Warehouse local (DuckDB)...")
        con = duckdb.connect("f1_database.db")
        con.execute("CREATE OR REPLACE TABLE resultados_pilotos AS SELECT * FROM df_processed")
        con.close()
        
        print("🏁 ¡Éxito! Base de datos 'f1_database.db' creada y lista.")

    except Exception as e:
        print(f"\n❌ Ups, algo falló: {e}")

if __name__ == "__main__":
    main()