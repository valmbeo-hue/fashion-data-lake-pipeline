from pyspark.sql.types import StructType, StructField, StringType, DoubleType, TimestampType
# Defining the 'Contract' for our Fashion Data 
fashion_event_schema = StructType([ 
  StructField("event_id", StringType(), False), 
  StructField("timestamp", TimestampType(), False), 
  StructField("user_id", StringType(), False),
  StructField("action", StringType(), True),
  StructField("product_id", StringType(), True), 
  StructField("category", StringType(), True), 
  StructField("price", DoubleType(), True), 
  StructField("currency", StringType(), True) ])
