
client<llm> GroqFast {
  provider openai-generic
  options {
    base_url "https://api.groq.com/openai/v1"
    api_key env.GROQ_API_KEY
    model "openai/gpt-oss-20b"
    max_completion_tokens 8192
    reasoning_effort "low"
  }
}

client<llm> Gemini{
  provider google-ai
  options {
    base_url "https://generativelanguage.googleapis.com/v1beta"
    api_key env.GEMINI_API_KEY
    model "gemini-3.5-flash"
  }
}

client<llm> RateLimitFallback{
  provider fallback
  options {
    strategy [
      GroqFast,
      Gemini
    ]
  }
}
// https://docs.boundaryml.com/docs/snippets/clients/retry
retry_policy Constant {
  max_retries 3
  strategy {
    type constant_delay
    delay_ms 200
  }
}

retry_policy Exponential {
  max_retries 2
  strategy {
    type exponential_backoff
    delay_ms 300
    multiplier 1.5
    max_delay_ms 10000
  }
}