import yaml 
from models import YamlDataModel
from pydantic import ValidationError 

import sys

def main(): 

    if len(sys.argv) > 1:
        path = sys.argv[1]

    else: 
        print("Please provide a YAML file for validation.")
        sys.exit(1)

    try: 
        with open(path, 'r') as yaml_file:
            data = yaml.safe_load(yaml_file)

        validate_data = YamlDataModel(**data)

        print(f"YAML validated successfully.")
        sys.exit(0)

    except ValidationError as e: 
        print("Validation Errors: ")

        for error in e.errors():
            loc = "->".join(map(str, error['loc']))
            msg = error['msg']
            print(f" - Field [{loc}]: {msg}")
        
        sys.exit(1)

    except FileNotFoundError as e: 
        print(f"File not found. Path {path}. Error: {e}")
        sys.exit(1)

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__": 
    main()