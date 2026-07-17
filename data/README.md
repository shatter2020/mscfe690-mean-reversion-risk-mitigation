# M4 Data Folder

The M4 project design uses the frozen team data snapshot named `Capstone_Data`.
The raw data are not included in this repository folder because the parquet files are large and may have sharing/licensing constraints.

Expected local/Colab data files:

- `EURUSD_m1.parquet`
- `XAUUSD_m1.parquet`
- `GER30_m1.parquet`
- `US500_m1.parquet`
- `NAS100_m1.parquet`

The dataset window is 2022-06-01T00:00:00Z to 2026-07-01T00:00:00Z, using MT5 M1 bid-price OHLC data. Signals should be generated from information known at the time of decision, using `bar_start_utc` for resampling and `available_at_utc` for point-in-time-safe modelling.

In Colab, upload the extracted `Capstone_Data` folder to Google Drive and set:

```python
DATA_ROOT = '/content/drive/MyDrive/Capstone_Data'
```

Do not commit passwords, broker credentials, or paid/raw vendor data unless the license explicitly allows sharing.
