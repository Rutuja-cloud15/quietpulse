import boto3

table = boto3.resource("dynamodb").Table("quietpulse_state")

def should_alert(url, status):
    prev = table.get_item(Key={"url": url}).get("Item", {}).get("status")
    table.put_item(Item={"url": url, "status": status})
    return status != "OK" and status != prev
