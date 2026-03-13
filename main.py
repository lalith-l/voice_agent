from fastapi import FastAPI, Request
import json
import uuid

app = FastAPI()

# Database
def get_order_data(order_id):
    try:
        with open('orders.json', 'r') as f:
            data = json.load(f)
        return data.get(str(order_id))
    except FileNotFoundError:
        return None

@app.post("/check_status")
async def check_status(request: Request):
    # 1. READ THE PACKET
    data = await request.json()
    print("\n📦 INCOMING PACKET:", json.dumps(data, indent=2)) # Debugging

    try:
        tool_call = data['message']['toolCalls'][0]
        tool_call_id = tool_call['id']
        
        args = tool_call['function']['arguments']
        if isinstance(args, str):
            args = json.loads(args)
        order_id = args.get('order_id')
        
    except (KeyError, IndexError, json.JSONDecodeError) as e:
        print(f"❌ Error parsing Vapi packet: {e}")
        return {"error": "Invalid Vapi Request Format"}

    print(f"🔎 Processing Order: {order_id} | Tracking ID: {tool_call_id}")

    order = get_order_data(order_id)
    result_text = ""

    if not order:
        result_text = f"System Checked: Order {order_id} not found."
    elif order["status"] == "Delayed":
        # Logic Trigger
        code = f"SORRY-{str(uuid.uuid4())[:4].upper()}"
        result_text = (
            f"ALERT: Order {order_id} is DELAYED due to {order['reason']}. "
            f"Compensation generated: Code {code} for $5 off."
        )
        print(f"✅ Generated Logic: {code}")
    else:
        result_text = f"Status Update: Order {order_id} is {order['status']}."

    response_payload = {
        "results": [
            {
                "toolCallId": tool_call_id,
                "result": result_text
            }
        ]
    }
    
    return response_payload