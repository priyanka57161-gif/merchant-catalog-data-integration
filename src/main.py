
from flask import Flask, request, jsonify
from src.catalog_ingestion import load_catalog
from src.catalog_validator import validate_catalog
import os

app = Flask(__name__)


@app.route("/validate-catalog", methods=["POST"])
def validate_catalog_api():
    uploaded_file = request.files.get("file")

    if uploaded_file is None:
        return jsonify({"error": "No file uploaded"}), 400

    file_path = os.path.join("/tmp", uploaded_file.filename)
    uploaded_file.save(file_path)

    try:
        catalog = load_catalog(file_path)
        errors = validate_catalog(catalog)

        return jsonify({
            "valid": len(errors) == 0,
            "errors": errors,
            "total_products": len(catalog)
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 400

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


if __name__ == "__main__":
    app.run(debug=True)
  
