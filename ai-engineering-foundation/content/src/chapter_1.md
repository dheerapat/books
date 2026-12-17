# Chapter 1: เรียกใช้งาน LLM ผ่าน OpenAI-compatible API

ผู้ให้บริการ LLM (รวมไปถึง program ที่ใช้รัน local LLM เช่น llama.cpp) โดยส่วนใหญ่แล้วมักจะเปิดให้เข้าถึงโมเดลได้ผ่าน API ที่เข้ากันได้กับ OpenAI
โดยจะมีอยู่ 2 รูปแบบคือ `/chat/completions` เรียกว่า Chat Completion API และ `/responses` เรียกว่า Responses API ในที่นี้จะขอกล่าวถึงเฉพาะ
Chat Completion API เนื่องจากเป็น universal standard ที่มีใช้มากที่สุด

โดยพื้นฐานที่สุด เราสามารถเรียกใช้งาน LLM ได้ผ่านทาง HTTP POST request ไปที่่ API endpoint ของผู้ให้บริการได้ดังนี้ (ตัวอย่างจาก [OpenAI](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create))

```bash
curl https://api.openai.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "gpt-6.2-astra",
    "messages": [
      {
        "role": "developer",
        "content": "You are a helpful assistant."
      },
      {
        "role": "user",
        "content": "Hello!"
      }
    ]
  }'

```

ซึ่ง server จะตอบกลับมาเป็น json ในลักษณะดังนี้ (จากคำสั่งข้างบน)

```json
{
  "id": "chatcmpl-EosOb38qwKnEe5EvHLQBFDHKz8XU4",
  "object": "chat.completion",
  "created": 1795794205,
  "model": "gpt-6.2-astra",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "Hello! What can I help you with today?",
        "refusal": null,
        "annotations": []
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 18,
    "completion_tokens": 13,
    "total_tokens": 31,
    "prompt_tokens_details": {
      "cached_tokens": 0,
      "cache_write_tokens": 0,
      "audio_tokens": 0
    },
    "completion_tokens_details": {
      "reasoning_tokens": 0,
      "audio_tokens": 0,
      "accepted_prediction_tokens": 0,
      "rejected_prediction_tokens": 0
    }
  },
  "service_tier": "default",
  "system_fingerprint": null
}
```

ดังนั้น โดยหลักการเบื้องต้นเราสามารถเรียกใช้งาน LLM จากผู้ให้บริการได้โดยใช้การสร้าง HTTP client ดังตัวอย่างนี้

> จากไฟล์ `chapter_1_ex_1.py`

```python
api_key = os.environ.get("OPENAI_API_KEY")
invoke_url = "https://api.openai.com/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Accept": "application/json",
}

payload = {
  "model": "gpt-6.2-sol",
  "messages": [
    {
      "role": "user",
      "content": "Say \"BANGKOK\" backward."
    }
  ]
}

response = requests.post(invoke_url, headers=headers, json=payload)
print(response.json())
```
