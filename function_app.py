import azure.functions as func

app = func.FunctionApp()


@app.route(route="welcome", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def welcome(req: func.HttpRequest) -> func.HttpResponse:
    name = req.params.get("name")

    if not name:
        return func.HttpResponse("Hello World", status_code=200)

    return func.HttpResponse(f"Welcome, {name}!", status_code=200)
