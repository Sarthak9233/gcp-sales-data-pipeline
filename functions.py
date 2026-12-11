
import functions_framework
from google.cloud import bigquery


@functions_framework.cloud_event
def hello_gcs(cloud_event):

    data = cloud_event.data

    event_id = cloud_event["id"]
    event_type = cloud_event["type"]

    bucket = data["bucket"]
    filename = data["name"]

    metageneration = data.get("metageneration")
    time_created = data.get("timeCreated")
    updated = data.get("updated")

    print(f"Event ID: {event_id}")
    print(f"Event type: {event_type}")
    print(f"Bucket: {bucket}")
    print(f"File: {filename}")
    print(f"Metageneration: {metageneration}")
    print(f"Created: {time_created}")
    print(f"Updated: {updated}")

    # Process only CSV files
    if not filename.lower().endswith(".csv"):
        print("Not a CSV file. Skipping.")
        return

    load_bq(bucket, filename)


def load_bq(bucket, filename):

    client = bigquery.Client()

    dataset = "sales"
    table = "orders"

    table_ref = client.dataset(dataset).table(table)

    job_config = bigquery.LoadJobConfig(
    source_format=bigquery.SourceFormat.CSV,
    skip_leading_rows=1,
    autodetect=False,
    write_disposition=bigquery.WriteDisposition.WRITE_APPEND,
    schema=[
        bigquery.SchemaField("order_id", "STRING"),
        bigquery.SchemaField("order_date", "DATE"),
        bigquery.SchemaField("country", "STRING"),
        bigquery.SchemaField("customer_id", "STRING"),
        bigquery.SchemaField("product_id", "STRING"),
        bigquery.SchemaField("product_category", "STRING"),
        bigquery.SchemaField("quantity", "INTEGER"),
        bigquery.SchemaField("unit_price", "FLOAT"),
        bigquery.SchemaField("currency", "STRING"),
        bigquery.SchemaField("payment_method", "STRING"),
        bigquery.SchemaField("order_status", "STRING"),
        bigquery.SchemaField("shipping_city", "STRING"),
    ]
)

    uri = f"gs://{bucket}/{filename}"

    load_job = client.load_table_from_uri(
        uri,
        table_ref,
        job_config=job_config
    )

    load_job.result()

    print(f"{load_job.output_rows} rows loaded into {table}.")
