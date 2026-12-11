
import pandas as pd
import time
from pathlib import Path
from ai_service import classify_ticket

PROJECT_PATH = Path(__file__).resolve().parent

def evaluate_model():

    test_df = pd.read_csv(
        PROJECT_PATH / "data/test_tickets.csv"
    )

    results = []

    for index, ticket in test_df.iterrows():

        print(f"Evaluating ticket {index + 1}/{len(test_df)}")

        record = ticket.to_dict()

        try:

            prediction = classify_ticket(
                ticket["subject"],
                ticket["body"]
            )

            for field in ["category", "priority", "sentiment", "team"]:

                record[f"predicted_{field}"] = prediction[field]

                record[f"{field}_correct"] = (
                    ticket[f"expected_{field}"] == prediction[field]
                )

            record["generated_reply"] = prediction["reply"]

            record["status"] = "Success"

            print("Classification successful")

        except Exception as e:

            for field in ["category", "priority", "sentiment", "team"]:

                record[f"predicted_{field}"] = "ERROR"
                record[f"{field}_correct"] = False

            record["generated_reply"] = ""
            record["status"] = "Failed"

            print("Classification failed:", str(e))

        results.append(record)

        time.sleep(5)

    evaluation_df = pd.DataFrame(results)

    evaluation_df.to_csv(
        PROJECT_PATH / "data/evaluation_results.csv",
        index=False
    )

    return evaluation_df
