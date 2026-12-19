import azure.functions as func
import logging

app = func.FunctionApp()


@app.route(
    route="SubmitMessage",
    methods=["GET", "POST"],
    auth_level=func.AuthLevel.ANONYMOUS
)
@app.queue_output(
    arg_name="message",
    queue_name="messages",
    connection="AzureWebJobsStorage"
)
def submit_message(req: func.HttpRequest, message: func.Out[str]) -> func.HttpResponse:

    logging.info("HTTP trigger received a request.")

    message_content = req.params.get("message")

    if not message_content:
        try:
            req_body = req.get_json()
        except ValueError:
            req_body = {}

        message_content = req_body.get("message")

    if not message_content:
        return func.HttpResponse(
            "Please provide a message.",
            status_code=400
        )

    message.set(message_content)

    return func.HttpResponse(
        f"Message successfully submitted: {message_content}",
        status_code=200
    )
