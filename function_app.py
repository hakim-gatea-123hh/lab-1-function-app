import logging
import azure.functions as func

app = func.FunctionApp()


@app.route(route="message", methods=["GET", "POST"], auth_level=func.AuthLevel.ANONYMOUS)
@app.queue_output(
    arg_name="out_queue",
    queue_name="messages",
    connection="AzureWebJobsStorage",
)
def handle_message(
    req: func.HttpRequest, out_queue: func.Out[str]
) -> func.HttpResponse:
    logging.info("HTTP trigger received a request.")

    msg = req.params.get("message")
    if not msg:
        try:
            req_body = req.get_json()
        except ValueError:
            req_body = {}
        msg = req_body.get("message")

    if not msg:
        return func.HttpResponse("Hello World", status_code=200)

    out_queue.set(msg)
    return func.HttpResponse(f"your message is {msg}", status_code=200)
