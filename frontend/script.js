async function predict() {

    const data = {
        Gas_Flow_Rate: parseFloat(document.getElementById("gas").value),
        Torch_Angle: parseFloat(document.getElementById("angle").value),
        Filler_Used: parseInt(document.getElementById("filler").value),
        Welding_Pass: parseInt(document.getElementById("pass").value),
        Flux_Used: parseInt(document.getElementById("flux").value),
        Root_Gap: parseFloat(document.getElementById("root").value),
        Arc_Gap: parseFloat(document.getElementById("arc").value),
        Heat_Input: parseFloat(document.getElementById("heat").value)
    };

    try {
        const response = await fetch("http://127.0.0.1:8000/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        document.getElementById("output").textContent =
            JSON.stringify(result.predictions, null, 2);

    } catch (error) {
        alert("Error connecting to API. Is the backend server running?");
        console.error("Connection error:", error);
    }
}