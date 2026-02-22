from pymongo import MongoClient
uri = "mongodb+srv://Najwaawaa:Najwadinda020@cluster0.35lqjsj.mongodb.net/?appName=Cluster0"
try:
 client = MongoClient(uri)
 print("Koneksi berhasil!")
 print(client.list_database_names())
except Exception as e:
 print("Koneksi gagal:", e)