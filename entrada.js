const btnBuscar = document.getElementById("btnBuscar");
const placaInput = document.getElementById("placaVeiculo");

let buscaRealizada = false;

// 🔍 BUSCAR RESERVA
btnBuscar.addEventListener("click", () => {
  const tipo = document.getElementById("tipoCadastro").value;
  const numReserva = document.getElementById("numReserva").value;
  const nomeReserva = document.getElementById("nomeReserva").value;

  if (!tipo) {
    alert("Selecione o tipo de identificação");
    return;
  }

  fetch("http://localhost:5000/buscar-reserva", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      tipo,
      numReserva,
      nomeReserva
    })
  })
    .then(res => res.json())
    .then(data => {
      if (data.erro) {
        alert(data.erro);
        return;
      }

      document.getElementById("numReserva").value = data.numReserva;
      document.getElementById("nomeReserva").value = data.nomeReserva;

      placaInput.disabled = false;
      buscaRealizada = true;
    })
    .catch(() => alert("Erro ao buscar reserva"));
});

// 🚗 CADASTRAR VEÍCULO
document.getElementById("formCadastro").addEventListener("submit", e => {
  e.preventDefault();

  if (!buscaRealizada) {
    alert("Faça a busca antes de cadastrar");
    return;
  }

  fetch("http://localhost:5000/cadastrar", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      tipoCadastro: document.getElementById("tipoCadastro").value,
      numReserva: document.getElementById("numReserva").value,
      nomeReserva: document.getElementById("nomeReserva").value,
      placaVeiculo: placaInput.value
    })
  })
    .then(res => res.json())
    .then(() => {
      alert("Cadastro realizado com sucesso!");
      location.reload();
    })
    .catch(() => alert("Erro ao cadastrar"));
});
