# Conversor de Unidades — AED N2

Aplicação web simples para converter unidades de comprimento, massa e temperatura. O projeto utiliza dois containers Docker que se comunicam por uma rede interna, conforme o EXTRA-EXTRA da atividade para grupos com quatro ou mais integrantes.

## Funcionalidades
- Comprimento: metro, quilômetro, centímetro e milímetro
- Massa: quilograma, grama, miligrama e tonelada
- Temperatura: Celsius, Fahrenheit e Kelvin
- Interface web e API de conversão separadas

## Arquitetura
- `web`: interface web Flask, recebe os dados do usuário e chama o serviço conversor.
- `converter`: API Flask separada, realiza os cálculos e devolve o resultado.
- Comunicação: HTTP pela rede interna criada pelo Docker Compose.

Veja `architecture.svg` para o mapa de arquitetura.

## Executar localmente com Docker
Pré-requisito: Docker Desktop instalado e aberto.

Na pasta raiz do projeto, execute:

```bash
docker compose up --build
```

Abra no navegador: http://localhost:8080

Para encerrar:

```bash
docker compose down
```

## Executar sem Docker (opcional)
Cada serviço possui suas próprias dependências e instruções no Dockerfile. A execução com Docker Compose é a forma recomendada para testar a arquitetura completa.

## Repositório
Depois de criar um repositório GitHub, envie todos os arquivos deste projeto. Não coloque senhas ou credenciais no repositório.
