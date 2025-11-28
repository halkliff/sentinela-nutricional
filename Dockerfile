# 1. Imagem Base: Python 3.12 (Versão leve 'slim')
FROM python:3.12-slim

# 2. Metadados do Engenheiro Aumentado
LABEL maintainer="Equipe Sentinela"
LABEL description="Sistema de Vigilância Nutricional Infantil"

# 3. Define diretório de trabalho dentro do container
WORKDIR /app

# 4. Variáveis de ambiente para otimizar Python no Docker
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 5. Instalação de dependências
# (Criaremos o requirements.txt abaixo)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copia o código fonte
COPY sentinela_nutricional.py .

# 7. Expõe a porta que o Flask usa
EXPOSE 5000

# 8. Comando para iniciar a aplicação
CMD ["python", "sentinela_nutricional.py"]