# sonarpy-demo
Projeto Python mínimo para demonstrar qualidade de código com **SonarQube** + **pytest** + **coverage**.

## Estrutura
- `src/sonarpy/math_utils.py`: funções simples (com 1-2 problemas propositalmente).
- `tests/test_math_utils.py`: testes com `pytest` e `pytest-cov` para cobertura.
- `sonar-project.properties`: configuração do SonarQube.
- `requirements.txt`: dependências de desenvolvimento.
- `pyproject.toml`: metadados mínimos do projeto.
- `.gitignore`: ignora artefatos locais.

## Como rodar localmente
1. Crie e ative um ambiente virtual (opcional, porém recomendado):
   ```bash
   python -m venv .venv && source .venv/bin/activate  # Linux/Mac
   # ou no Windows:
   # python -m venv .venv && .venv\Scripts\activate
   ```
2. Instale dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Rode testes com cobertura (gera `coverage.xml`):
   ```bash
   pytest --maxfail=1 -q --cov=src --cov-report xml:coverage.xml
   ```

## Subindo o SonarQube via Docker (modo rápido)
```bash
docker run -d --name sonarqube -p 9000:9000 sonarqube:lts
# Acesse http://localhost:9000  (login inicial: admin / admin)
```

## Analisando o projeto com o Sonar Scanner (Docker)
1. No SonarQube (web), crie um **projeto** e gere um **token** de usuário.
2. Com `coverage.xml` gerado (ver seção de testes), rode:
   ```bash
   docker run --rm              -e SONAR_HOST_URL="http://host.docker.internal:9000"              -e SONAR_LOGIN="SEU_TOKEN_AQUI"              -v "$PWD":/usr/src              sonarsource/sonar-scanner-cli
   ```

> Dica: ajuste o `sonar.projectKey` em `sonar-project.properties` se desejar.

## O que o SonarQube deve apontar neste demo
- Risco de divisão por zero em `divide`.
- Estilo/complexidade desnecessária em `factorial` (recursão sem validação).
- Falhas de robustez em `compute_stats` se a lista for vazia.
