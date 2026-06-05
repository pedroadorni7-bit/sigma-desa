import { useState } from "react";
import "./App.css";
import { MapContainer, TileLayer, Marker, Popup, useMapEvents } from "react-leaflet";

function MapClickHandler({ setLatitude, setLongitude }) {
  useMapEvents({
    click(e) {
      setLatitude(e.latlng.lat);
      setLongitude(e.latlng.lng);
    },
  });

  return null;
}

function App() {
  const [email, setEmail] = useState("");
  const [senha, setSenha] = useState("");
  const [token, setToken] = useState("");

  const [produtos, setProdutos] = useState([]);
  const [nome, setNome] = useState("");
  const [descricao, setDescricao] = useState("");
  const [valor, setValor] = useState("");
  const [editandoId, setEditandoId] = useState(null);

  const [produtoId, setProdutoId] = useState("");
  const [quantidade, setQuantidade] = useState("");
  const [tipo, setTipo] = useState("entrada");
  const [caixa, setCaixa] = useState(null);

  const [usosSolo, setUsosSolo] = useState([]);
  const [usoSelecionado, setUsoSelecionado] = useState("");
  const [areaUso, setAreaUso] = useState(null);
  const [latitude, setLatitude] = useState("");
  const [longitude, setLongitude] = useState("");
  const [pontosGIS, setPontosGIS] = useState([]);

  const fazerLogin = async () => {
    const response = await fetch("http://127.0.0.1:8000/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, senha }),
    });

    const data = await response.json();

    if (data.access_token) {
      localStorage.setItem("token", data.access_token);
      setToken(data.access_token);
      alert("Login realizado com sucesso!");
      listarProdutos();
      listarUsosSolo();
      listarPontosGIS();
    } else {
      alert(data.detail || "Erro ao fazer login");
    }
  };

  const listarProdutos = async () => {
    const response = await fetch("http://127.0.0.1:8000/produtos");
    const data = await response.json();
    setProdutos(data);
  };

  const salvarProduto = async () => {
    const url = editandoId
      ? `http://127.0.0.1:8000/produtos/${editandoId}`
      : "http://127.0.0.1:8000/produtos";

    const method = editandoId ? "PUT" : "POST";

    const response = await fetch(url, {
      method,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        nome,
        descricao,
        valor: Number(valor),
      }),
    });

    if (response.ok) {
      alert(editandoId ? "Produto atualizado!" : "Produto cadastrado!");
      setNome("");
      setDescricao("");
      setValor("");
      setEditandoId(null);
      listarProdutos();
    } else {
      alert("Erro ao salvar produto");
    }
  };

  const prepararEdicao = (produto) => {
    setEditandoId(produto.id);
    setNome(produto.nome);
    setDescricao(produto.descricao);
    setValor(produto.valor);
  };

  const deletarProduto = async (id) => {
    const response = await fetch(`http://127.0.0.1:8000/produtos/${id}`, {
      method: "DELETE",
    });

    if (response.ok) {
      alert("Produto excluído!");
      listarProdutos();
    } else {
      const data = await response.json();
      alert(data.detail || "Erro ao excluir produto");
    }
  };

  const carregarCaixa = async () => {
    const response = await fetch("http://127.0.0.1:8000/caixa");
    const data = await response.json();
    setCaixa(data);
  };

  const registrarMovimentacao = async () => {
    const response = await fetch("http://127.0.0.1:8000/caixa/movimentacao", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        produto_id: Number(produtoId),
        quantidade: Number(quantidade),
        tipo,
      }),
    });

    if (response.ok) {
      alert("Movimentação registrada!");
      setProdutoId("");
      setQuantidade("");
      carregarCaixa();
    } else {
      alert("Erro ao registrar movimentação");
    }
  };

  const listarUsosSolo = async () => {
    const response = await fetch("http://127.0.0.1:8000/gis/usos-solo");
    const data = await response.json();
    setUsosSolo(data.usos_solo);
  };

  const consultarArea = async () => {
    const response = await fetch(
      `http://127.0.0.1:8000/gis/area/${usoSelecionado}`
    );

    const data = await response.json();

    if (response.ok) {
      setAreaUso(data);
    } else {
      alert(data.detail || "Erro ao consultar área");
    }
  };

  const salvarPontoGIS = async () => {
    const response = await fetch("http://127.0.0.1:8000/gis/ponto", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        latitude: Number(latitude),
        longitude: Number(longitude),
      }),
    });

    const data = await response.json();

    if (response.ok) {
      alert("Ponto GIS salvo!");
      setLatitude("");
      setLongitude("");
      listarPontosGIS();
    } else {
      alert(data.detail || "Erro ao salvar ponto");
    }
  };

  const listarPontosGIS = async () => {
    const response = await fetch("http://127.0.0.1:8000/gis/pontos");
    const data = await response.json();
    setPontosGIS(data);
  };

  return (
    <div className="container">
      <h1>Sigma Challenge - Stock Control</h1>

      {!token && (
        <>  
        <div>
          <h2>Login</h2>

          <input
            type="email"
            placeholder="Email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />

          <br />
          <br />

          <input
            type="password"
            placeholder="Senha"
            value={senha}
            onChange={(e) => setSenha(e.target.value)}
          />

          <br />
          <br />

          <button onClick={fazerLogin}>Entrar</button>
        </div>
        </>
      )}

      {token && (
        
        <div className="section">
          <h2>Produtos</h2>

          <input
            placeholder="Nome"
            value={nome}
            onChange={(e) => setNome(e.target.value)}
          />

          <br />
          <br />

          <input
            placeholder="Descrição"
            value={descricao}
            onChange={(e) => setDescricao(e.target.value)}
          />

          <br />
          <br />

          <input
            type="number"
            placeholder="Valor"
            value={valor}
            onChange={(e) => setValor(e.target.value)}
          />

          <br />
          <br />

          <button className="success" onClick={salvarProduto}>
            {editandoId ? "Atualizar Produto" : "Cadastrar Produto"}
          </button>

          {editandoId && (
            <button
              onClick={() => {
                setEditandoId(null);
                setNome("");
                setDescricao("");
                setValor("");
              }}
            >
              Cancelar edição
            </button>
          )}

          <br />
          <br />

          <button onClick={listarProdutos}>Atualizar Lista</button>

          <h3>Lista de Produtos</h3>

          <ul>
            {produtos.map((produto) => (
              <li key={produto.id}>
                {produto.nome} - {produto.descricao} - R$ {produto.valor}

                <button onClick={() => prepararEdicao(produto)}>Editar</button>

                <button
                  className="danger"
                  onClick={() => deletarProduto(produto.id)}
                >
                  Excluir
                </button>
              </li>
            ))}
          </ul>

          <hr />
         <div className="section">   
          <h2>Caixa</h2>

          <input
            type="number"
            placeholder="ID do Produto"
            value={produtoId}
            onChange={(e) => setProdutoId(e.target.value)}
          />

          <br />
          <br />

          <input
            type="number"
            placeholder="Quantidade"
            value={quantidade}
            onChange={(e) => setQuantidade(e.target.value)}
          />

          <br />
          <br />

          <select value={tipo} onChange={(e) => setTipo(e.target.value)}>
            <option value="entrada">Entrada</option>
            <option value="saida">Saída</option>
          </select>

          <br />
          <br />

          <button onClick={registrarMovimentacao}>
            Registrar Movimentação
          </button>

          <button onClick={carregarCaixa}>Atualizar Caixa</button>

          {caixa && (
            <div>
              <h3>Total em Caixa: R$ {caixa.total_caixa}</h3>
              <pre>{JSON.stringify(caixa.movimentacoes, null, 2)}</pre>
            </div>
          )}
        </div>
          <hr />
        <div className="section">
          <h2>GIS - Uso do Solo</h2>

          <button onClick={listarUsosSolo}>Carregar Usos do Solo</button>

          <br />
          <br />

          <select
            value={usoSelecionado}
            onChange={(e) => setUsoSelecionado(e.target.value)}
          >
            <option value="">Selecione um uso do solo</option>

            {usosSolo.map((uso) => (
              <option key={uso} value={uso}>
                {uso}
              </option>
            ))}
          </select>

          <button onClick={consultarArea}>Consultar Área</button>

          {areaUso && (
            <p>
              Área total de {areaUso.uso}: {areaUso.area_total_ha} hectares
            </p>
          )}
        </div>
        <div className="section"> 

          <h3>Mapa</h3>

<MapContainer
  center={[-20.48, -49.57]}
  zoom={12}
  style={{ height: "400px", width: "100%" }}
>
  <TileLayer
    attribution='&copy; OpenStreetMap contributors'
    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
  />

  <MapClickHandler
    setLatitude={setLatitude}
    setLongitude={setLongitude}
  />

  {pontosGIS.map((ponto) => (
    <Marker
      key={ponto.id}
      position={[ponto.latitude, ponto.longitude]}
    >
      <Popup>
        {ponto.descricao_uso_solo}
      </Popup>
    </Marker>
  ))}
</MapContainer>

<br />
          <h3>Salvar Ponto GIS</h3>

          <input
            type="number"
            placeholder="Latitude"
            value={latitude}
            onChange={(e) => setLatitude(e.target.value)}
          />

          <br />
          <br />

          <input
            type="number"
            placeholder="Longitude"
            value={longitude}
            onChange={(e) => setLongitude(e.target.value)}
          />

          <br />
          <br />

          <button onClick={salvarPontoGIS}>Salvar Ponto</button>

          <button onClick={listarPontosGIS}>Listar Pontos</button>

          <h3>Pontos Salvos</h3>

          <ul>
            {pontosGIS.map((ponto) => (
              <li key={ponto.id}>
                Lat: {ponto.latitude} | Long: {ponto.longitude} | Uso:{" "}
                {ponto.descricao_uso_solo}
              </li>
            ))}
          </ul>
        </div>
      </div>  
      )}
      
    </div>
  );
}

export default App;