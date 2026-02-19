document.getElementById("btnBuscar").addEventListener("click", async () => {
  const placaInput = document.getElementById("placaveiculo");
  const statusInput = document.getElementById("status");

  const placa = placaInput.value.trim().toUpperCase();

  if (!placa) {
    alert("Digite a placa");
    return;
  }

  try {
    const response = await fetch("http://127.0.0.1:5000/buscar-placa", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ placa })
    });

    const data = await response.json();
    console.log("RETORNO DO BACKEND:", data);

    if (!response.ok) {
      statusInput.value = "Placa não encontrada";
      return;
    }

    statusInput.value = data.status || "Sem status";

  } catch (error) {
    console.error(error);
    statusInput.value = "Erro ao buscar";
  }
});
