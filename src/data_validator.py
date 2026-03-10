def validate_data(df):

    report = {}

    report["Total Rows"] = df.shape[0]
    report["Total Columns"] = df.shape[1]
    report["Duplicate Rows"] = df.duplicated().sum()
    report["Missing Values"] = df.isnull().sum().to_dict()
    report["Data Types"] = df.dtypes.astype(str).to_dict()

    return report


def save_report(report, path):

    with open(path, "w") as f:

        f.write("DATA QUALITY REPORT\n")
        f.write("===================\n\n")

        for key, value in report.items():
            f.write(f"{key}:\n")

            if isinstance(value, dict):
                for k, v in value.items():
                    f.write(f"  {k}: {v}\n")
            else:
                f.write(f"  {value}\n")

            f.write("\n")