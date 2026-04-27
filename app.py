# import pickle
# import pandas as pd
# from fastapi import FastAPI, Request, Form
# from fastapi.templating import Jinja2Templates

# app = FastAPI()

# templates = Jinja2Templates(directory="templates")

# with open("model.pkl", "rb") as f:
#     model = pickle.load(f)

# def explain(data):
#     issues = []

#     if data["interest_rate"] > 36:
#         issues.append("High interest rate")
#     if data["late_fee"] > 1000:
#         issues.append("High late fee")
#     if data["billing_cycle"] < 25:
#         issues.append("Short billing cycle")
#     if data["minimum_payment"] > 10:
#         issues.append("High minimum payment")
#     if data["disclosure_provided"] == 0:
#         issues.append("No disclosure")

#     return issues if issues else ["Looks compliant"]

# @app.get("/")
# def home(request: Request):
#     return templates.TemplateResponse(
#         request,
#         "index.html",
#         {
#             "result": None
#         }
#     )


# @app.post("/predict")
# def predict(
#     request: Request,
#     interest_rate: float = Form(...),
#     late_fee: float = Form(...),
#     annual_fee: float = Form(...),
#     billing_cycle: int = Form(...),
#     minimum_payment: float = Form(...),
#     disclosure_provided: int = Form(...)
# ):
#     data = {
#         "interest_rate": interest_rate,
#         "late_fee": late_fee,
#         "annual_fee": annual_fee,
#         "billing_cycle": billing_cycle,
#         "minimum_payment": minimum_payment,
#         "disclosure_provided": disclosure_provided
#     }

#     df = pd.DataFrame([data])

#     prediction = model.predict(df)[0]
#     probability = model.predict_proba(df)[0]

#     label = "Compliant" if prediction == 1 else "Non-Compliant"
#     confidence = round(max(probability) * 100, 2)

#     return templates.TemplateResponse(
#     request,
#     "index.html",
#     {
#         "result": {
#             "prediction": label,
#             "confidence": confidence,
#             "issues": explain(data)
#         }
#     }
# )