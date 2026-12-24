import yaml
import io
import zipfile

with zipfile.ZipFile(yaml_zip, "r") as zip_ref:
    for file_name in zip_ref.namelist():
        if file_name.lower().endswith(".yaml"):
            with zip_ref.open(file_name, "r") as file_ref:
                text_data = io.TextIOWrapper(file_ref, encoding="latin-1").read()
                try:
                    yamls_d[file_name]=yaml.safe_load(text_data)
                except Exception as e:
                    print(f"{file_name} failed extraction {e} ")
