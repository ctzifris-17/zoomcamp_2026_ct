first = True


for batch in pf.iter_batches(batch_size=100_000):
    df_chunk = batch.to_pandas()


    if first:
# Create table schema (no data)
        df_chunk.head(0).to_sql(
        name="green_tripdata_data",
        con=engine,
        if_exists="replace",
        index=False
    )
    first = False
    print("Table created")


    # Insert chunk
    df_chunk.to_sql(
    name="green_tripdata_data",
    con=engine,
    if_exists="append",
    index=False
    )


    print("Inserted:", len(df_chunk))