def test_criar_jogador(client):
    payload = {"nome": "Mateus", "posicao": "Ponteiro", "numero_camisa": 7, "titular": True}
    response = client.post("/jogadores", json=payload)
    assert response.status_code == 201
    assert response.json()["nome"] == "Mateus"

def test_listar_jogadores(client, jogador_existente):
    response = client.get("/jogadores")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["nome"] == "Carlos"

def test_buscar_jogador(client, jogador_existente):
    id_jogador = jogador_existente["id"]
    response = client.get(f"/jogadores/{id_jogador}")
    assert response.status_code == 200
    assert response.json()["posicao"] == "Levantador"

# Novo Teste: Validando a operação de UPDATE (PUT)
def test_atualizar_jogador(client, jogador_existente):
    id_jogador = jogador_existente["id"]
    payload_atualizacao = {"posicao": "Líbero", "numero_camisa": 10}
    
    response = client.put(f"/jogadores/{id_jogador}", json=payload_atualizacao)
    assert response.status_code == 200
    
    data = response.json()
    assert data["posicao"] == "Líbero"
    assert data["numero_camisa"] == 10
    assert data["nome"] == "Carlos" # O nome deve permanecer o mesmo

def test_remover_jogador(client, jogador_existente):
    id_jogador = jogador_existente["id"]
    response = client.delete(f"/jogadores/{id_jogador}")
    assert response.status_code == 204
    
    # Confirma que foi deletado
    response_get = client.get(f"/jogadores/{id_jogador}")
    assert response_get.status_code == 404