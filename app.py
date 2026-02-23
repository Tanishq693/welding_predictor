from fastapi import FastAPI
from pydantic import BaseModel
from predictor import predict_welding_parameter
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class WeldingInput(BaseModel):
    Gas_Flow_Rate: float
    Torch_Angle: float
    Filler_Used: int
    Welding_Pass: int
    Flux_Used: int
    Root_Gap: float
    Arc_Gap: float
    Heat_Input: float

@app.post("/predict")
def predict(data: WeldingInput):

    input_list = [
        data.Gas_Flow_Rate,
        data.Torch_Angle,
        data.Filler_Used,
        data.Welding_Pass,
        data.Flux_Used,
        data.Root_Gap,
        data.Arc_Gap,
        data.Heat_Input
    ]

    predictions = predict_welding_parameter(input_list)

    summary = "AI summary will be generated here."

    return {
        "predictions": predictions,
        "summary": summary
    }
