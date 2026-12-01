# Conversor de Unidades — AED N2

Aplicação web para conversão de unidades de **comprimento, massa e temperatura**. O projeto foi desenvolvido para a atividade de Arquitetura de Computadores II / AED N2 e utiliza dois serviços containerizados, que se comunicam por HTTP.

## Aplicação publicada

- **Interface web:** https://conversor-unidades-aed3.onrender.com/
- **API (health check):** https://conversor-unidades-aed2.onrender.com/health
- **Repositório:** https://github.com/DiZinZ/conversor-unidades-aed

> Os serviços gratuitos de hospedagem podem entrar em suspensão após um período sem acesso. A primeira abertura pode demorar para iniciar.

## Funcionalidades

- Comprimento: metro (m), quilômetro (km), centímetro (cm), milímetro (mm).
- Massa: quilograma (kg), grama (g), miligrama (mg), tonelada (t).
- Temperatura: Celsius (C), Fahrenheit (F), Kelvin (K).
- Formulário web para selecionar categoria, valor, unidade de origem e destino.
- API independente para realizar os cálculos e retornar JSON.
- Validação de categoria/unidades e resposta de erro para dados inválidos.

## Arquitetura

- **web:** aplicação Flask que apresenta a interface, recebe os dados do formulário e chama a API via HTTP.
- **converter:** API Flask que recebe os dados de conversão, calcula o resultado e devolve JSON.
- **Docker:** cada serviço tem seu próprio Dockerfile.
- **Docker Compose:** inicia os dois containers e configura a comunicação local por rede interna.

O mapa de arquitetura está em [`architecture.svg`](architecture.svg).

## Como executar localmente

### Requisitos

- Docker Desktop instalado e em execução.
- Git (ou baixar o repositório como ZIP).

### Passos

1. Clone o repositório:

   ```bash
   git clone https://github.com/DiZinZ/conversor-unidades-aed.git
   cd conversor-unidades-aed
   ```

2. Construa e inicie os dois serviços:

   ```bash
   docker compose up --build
   ```

3. Abra a aplicação:

   http://localhost:8080

4. Para encerrar:

   ```bash
   docker compose down
   ```

## Como a comunicação funciona localmente

O Docker Compose define a variável `CONVERSION_API_URL` no serviço web com o endereço interno `http://converter:5001`. O nome `converter` é resolvido pela rede criada pelo Compose; a API não precisa expor a porta ao computador host.

## API

### `GET /health`

Verifica se a API está ativa. Exemplo de resposta:

```json
{
  "status": "ok",
  "service": "converter"
}
```

### `POST /convert`

Recebe JSON com valor, categoria, unidade de origem e unidade de destino.

Exemplo de requisição:

```json
{
  "value": 10,
  "category": "mass",
  "from_unit": "t",
  "to_unit": "kg"
}
```

Exemplo de resposta:

```json
{
  "result": 10000
}
```

Categorias aceitas: `length`, `mass`, `temperature`.

## Deploy em nuvem (Render)

Os serviços são publicados separadamente no Render, cada um usando seu Dockerfile:

- Serviço web: `web` (interface).
- Serviço API: `converter` (cálculos).

No serviço `conversor-web`, configure a variável de ambiente:

- `CONVERSION_API_URL=https://conversor-unidades-aed2.onrender.com`

A interface usa essa variável para encaminhar as requisições de conversão ao serviço API. A URL pública da aplicação é a indicada no início deste README.

## Estrutura do repositório

```text
conversor-unidades-aed/
├── docker-compose.yml
├── README.md
├── architecture.svg
├── web/
│   ├── Dockerfile
│   ├── app.py
│   ├── requirements.txt
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── style.css
└── converter/
    ├── Dockerfile
    ├── service.py
    └── requirements.txt
```

## Teste sugerido para demonstração

1. Abra a aplicação web publicada.
2. Selecione **Massa**.
3. Digite `10`.
4. Unidade de origem: `t`.
5. Unidade de destino: `kg`.
6. Clique em **Converter**.
7. Resultado esperado: **10000 kg**.

## Objetivo acadêmico

Demonstrar uma aplicação funcional, containerização com Docker, execução de dois serviços separados, comunicação entre containers, repositório GitHub, documentação de execução e publicação em nuvem.
