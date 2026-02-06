import os
import time
import logging

# --- Configurações Iniciais ---
LOG_DIR = "logs"          # Pasta onde os logs serão salvos
TEMP_DIRS = ["/tmp", "/var/tmp"]  # Diretórios que serão verificados para limpeza
DAYS_OLD = 7              # Tempo de vida máximo do arquivo (em dias) antes da remoção

# Garante que a pasta de logs exista; não faz nada se já existir
os.makedirs(LOG_DIR, exist_ok=True)

# Configuração do sistema de logs (arquivo, nível de detalhe e formato da mensagem)
logging.basicConfig(
    filename=f"{LOG_DIR}/disk_cleanup.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def cleanup():
    """Percorre os diretórios temporários e remove arquivos antigos."""
    now = time.time()  # Obtém o timestamp atual em segundos

    for directory in TEMP_DIRS:
        # Verifica se o diretório existe antes de começar
        if not os.path.exists(directory):
            logging.warning(f"Diretório não encontrado: {directory}")
            continue

        # os.walk percorre toda a árvore de diretórios (subpastas e arquivos)
        for root, dirs, files in os.walk(directory):
            for file in files:
                path = os.path.join(root, file)  # Monta o caminho completo do arquivo

                try:
                    # Verifica se a última data de modificação é anterior ao limite (86400 segundos = 1 dia)
                    if os.stat(path).st_mtime < now - DAYS_OLD * 86400:
                        os.remove(path)
                        logging.info(f"Removido: {path}")
                except Exception as e:
                    # Registra erros (ex: falta de permissão ou arquivo que sumiu durante o processo)
                    logging.error(f"Falha ao remover {path}: {e}")

if __name__ == "__main__":
    # Inicia o processo de limpeza
    logging.info("Iniciando limpeza de disco...")
    cleanup()
    logging.info("Limpeza concluída.")
