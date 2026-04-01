"""
Minimal vLLM demo server (示ative).
- 启动后可通过命令行或 HTTP 调用生成文本。
注意：根据 vLLM 版本，API 可能略有差异，请参照官方 README 调整。
"""
import time
from vllm import LLM  # 如报错请查看 vllm 文档
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 选择一个小模型作为 demo（本地/HF 名称），或自己下载的模型路径
MODEL = "facebook/opt-125m"

# 初始化 vLLM（大部分开销在此）
llm = LLM(model=MODEL, n_ctx=2048)  # 参数依据实际 API 调整

class Query(BaseModel):
    prompt: str
    max_tokens: int = 128

@app.post("/generate")
def generate(q: Query):
    start = time.time()
    # 下面为示意：按你安装的 vllm API 使用相应调用方式
    outputs = llm.generate(q.prompt, max_tokens=q.max_tokens)
    text = outputs[0].text if isinstance(outputs, list) else str(outputs)
    latency = time.time() - start
    return {"text": text, "latency_s": latency}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)