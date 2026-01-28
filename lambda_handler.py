import json
from predict import predict_placement

def handler(event, context):
    try:
        if "body" in event and event["body"] is not None:
            body = event["body"]
            if isinstance(body, str):
                body = json.loads(body)
        else:
            body = event

        prediction = predict_placement(body)

        return {
            "statusCode": 200,
            "body": json.dumps({"prediction": prediction})
        }

    except Exception as e:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(e)})
        }
