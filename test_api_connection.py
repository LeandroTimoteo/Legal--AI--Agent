import os
from pathlib import Path

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, OpenAI


def main() -> int:
    load_dotenv(dotenv_path=Path(__file__).with_name(".env"), override=True)
    if os.getenv("GROQ_API_KEY"):
        provider = "Groq"
        api_key = os.getenv("GROQ_API_KEY")
        model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
        base_url = "https://api.groq.com/openai/v1"
    elif os.getenv("OLLAMA_API_KEY"):
        provider = "Ollama Cloud"
        api_key = os.getenv("OLLAMA_API_KEY")
        model = os.getenv("OLLAMA_MODEL", "deepseek-v4.1-flash")
        base_url = "https://ollama.com/v1"
    elif os.getenv("HF_TOKEN"):
        provider = "Hugging Face"
        api_key = os.getenv("HF_TOKEN")
        model = os.getenv("DEFAULT_MODEL", "openai/gpt-oss-120b:fastest")
        base_url = "https://router.huggingface.co/v1"
    else:
        print("Nenhuma chave de API encontrada no .env.")
        return 2

    client = OpenAI(
        api_key=api_key,
        base_url=base_url,
        timeout=45.0,
        max_retries=0,
    )

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Responda apenas: CONEXAO OK"}],
            max_tokens=128,
        )
    except APIStatusError as error:
        if error.status_code == 402:
            print(f"{provider} recebeu a solicitação, mas informou uma exigência de créditos ou faturamento.")
        elif error.status_code in (401, 403):
            print(f"{provider} rejeitou a chave; confira se ela está ativa e tem acesso ao serviço.")
        else:
            print(f"Erro da API {provider}: HTTP {error.status_code}.")
        return 1
    except APIConnectionError:
        print(f"Não foi possível conectar ao serviço {provider}.")
        return 1

    answer = response.choices[0].message.content if response.choices else None
    if not answer or not answer.strip():
        print("A API respondeu, mas não retornou texto.")
        return 1

    print(f"Conexão {provider} OK; modelo: {response.model}.")
    print("Resposta não vazia recebida.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
