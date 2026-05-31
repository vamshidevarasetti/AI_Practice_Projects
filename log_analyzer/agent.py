import os
from dotenv import load_dotenv
from huggingface_hub import login
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, AutoConfig

class LogAnalyzerAgent:
    def __init__(self):
        load_dotenv()
        hf_token = os.getenv("HF_API_KEY")   # <-- match .env name
        if hf_token:
            login(token=hf_token)

        model_name = "google/flan-t5-base"
        config = AutoConfig.from_pretrained(model_name, tie_word_embeddings=False)
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name, config=config)

    def analyze(self, log_content: str) -> str:
        prompt = f"""
        You are an AI agent analyzing logs from an Adaptive log.
        Summarize the log by identifying all failures, fatal errors, warnings,
        and application terminations. Provide reasoning for each issue and
        produce a concise summary of the overall system health.

        Log content:
        {log_content}
        """
        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True)
        outputs = self.model.generate(**inputs, max_length=512)
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)
