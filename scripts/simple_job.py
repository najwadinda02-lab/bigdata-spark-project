import os
import sys

# 1. MEMAKSA LOKASI PYTHON (Agar tidak lari ke Microsoft Store)
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

# 2. FIX UNTUK JAVA TERBARU (Mengatasi error getSubject/UnsupportedOperationException)
os.environ['PYSPARK_SUBMIT_ARGS'] = '--conf "spark.driver.extraJavaOptions=-Djdk.security.allowNonCausedByAccess=true" --conf "spark.executor.extraJavaOptions=-Djdk.security.allowNonCausedByAccess=true" pyspark-shell'

from pyspark.sql import SparkSession

def main():
    try:
        # 3. Membuat sesi Spark dengan tambahan proteksi error
        spark = SparkSession.builder \
            .appName("TugasSparkNajwa") \
            .config("spark.driver.host", "127.0.0.1") \
            .config("spark.ui.showConsoleProgress", "false") \
            .getOrCreate()

        # 4. Data Sederhana
        data = [
            ("Elektronik", 1500), 
            ("Pakaian", 200), 
            ("Elektronik", 3000), 
            ("Buku", 100)
        ]
        columns = ["Kategori", "Total"]

        # 5. Eksekusi Data
        df = spark.createDataFrame(data, columns)
        
        print("\n" + "="*45)
        print("      HASIL PENGOLAHAN DATA BERHASIL!")
        print("="*45)
        
        # Menampilkan hasil
        df.groupBy("Kategori").sum("Total").show()
        
        print("="*45)
        
        spark.stop()
        print("Program Selesai.")

    except Exception as e:
        print(f"\nOops, masih ada error: {e}")

if __name__ == "__main__":
    main()