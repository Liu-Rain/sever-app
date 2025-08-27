from flask import Flask
from flask import request
import pandas as pd
import csv


app = Flask(__name__)
@app.get("/")
def root():
    return "Hello, World!"


@app.route('/api', methods=['GET', 'POST', 'DELETE'])
def api():
    try:
        if request.method == 'GET':
            df = pd.read_csv("backend_users.csv")
            return {"average_age": float(df["Age"].mean())}

        elif request.method == 'POST':

            try:
                data = request.json
                print(f"Received data: {data}")                
                df = pd.read_csv("backend_users.csv")
                for row in data:
                    # Validate input data starts
                    if row["Age"]>100 or row["Age"]<0: # 0<=age<=100
                        raise ValueError(f"Age should be between 0 and 100, not {row['Age']}")
                    if not row["Name"]:
                        raise ValueError("Name is required") # name must be provided
                    # Validate input data ends
                    if row["Name"] in df["Name"].values:
                        df.loc[df["Name"] == row["Name"], "Age"] = row["Age"]
                    else:
                        df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
                df.to_csv("backend_users.csv", index=False)
                return {"message": "User data updated successfully"}, 200
            except ValueError as e:
                return {"error": str(e)}, 400

        elif request.method == 'DELETE':
            try:
                data = request.json
                if not data["Name"]:
                    raise ValueError("Name is required")
                df = pd.read_csv("backend_users.csv")

                df = df[df["Name"]!=data["Name"]]
                df.to_csv("backend_users.csv", index=False)
                return {"message": "User data deleted successfully"}, 200
            except ValueError as e:
                return {"error": str(e)}, 400

        else:
            return {"error": f"Method {request.method} not allowed"}, 405
    except Exception as e:
        return {"error": str(e)}, 500
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)