from pyspark.sql import SparkSession 
from pyspark.sql.functions import col, sha2, concat, lit 
# This line "borrows" the rules you wrote in Step 2 
from schema import fashion_event_schema 

def run_transformation(): 
  # 1. Start the Spark Engine 
  spark = SparkSession.builder \ 
  .appName("ZalandoDataLakeProcessing") \ 
  .getOrCreate()

  # 2. Load the raw data from Step 3 
  # We apply the 'schema' here to make sure the data is valid 
  df = spark.read.schema(fashion_event_schema).json("raw_data.json")

  # 3. GDPR Compliance (The Security Step) 
  # We scramble the user_id so it is no longer 'Private Information' 
  cleansed_df = df.withColumn( 
    "user_id_secured", 
    sha2(concat(col("user_id"), lit("ZALANDO_SALT_2026")), 256) 
  ).drop("user_id") 

  # 4. Save the "Clean" data as Parquet 
  # Parquet is the professional format Zalando uses for Big Data
  cleansed_df.write.mode("overwrite").parquet("output/cleansed_fashion_data")
  
  print("Success: Data has been secured and converted to Parquet.")
  
  if __name__ == "__main__": run_transformation()
